"""Generate a narration MP3 for a blog post using Kokoro TTS.

Local dev tool only - not part of the deployed Jekyll site. Extracts the
post's narrative paragraphs (skipping images, captions, back-links, and the
Sources section) and synthesizes them with Kokoro (hexgrad/Kokoro-82M,
Apache 2.0 licensed - both code and weights), voice bm_george by default
(British male; switched from af_heart 2026-08-21 after Chris compared it
on the Victoria Memorial Hall post and preferred it - see project memory).

Kokoro replaced edge-tts (2026-08) because edge-tts is an unofficial wrapper
around Microsoft Edge's "Read Aloud" feature with no clear license for
redistributing the synthesized audio in published posts/videos. Kokoro's
Apache 2.0 license resolves that ambiguity outright. Runs fine on CPU - no
GPU needed, quality is identical either way, just slower per-sentence.

Real per-sentence timestamps come free as a byproduct: each sentence is
synthesized as its own Kokoro call (see split_sentences() below - Kokoro's
own internal chunking is phoneme-length-driven, not sentence-aligned, so we
do our own splitting first), and its exact audio duration becomes that
sentence's timing. Written alongside the audio as <out>.timing.json and
<out>.srt - use these instead of guessing at even timing splits when
syncing captions/video to the audio.

Requires: pip install kokoro soundfile
(torch is a kokoro dependency; CPU-only build is fine: pip install torch
--index-url https://download.pytorch.org/whl/cpu)
First run downloads the model from Hugging Face (hexgrad/Kokoro-82M).

Usage:
    python scripts/generate_narration.py _posts/<file>.md audio/<slug>.mp3 [--voice bm_george]
"""
import argparse
import hashlib
import json
import multiprocessing
import os
import re
import sys
import warnings

BACK_LINK_RE = re.compile(r"^\[←\s*Back to all posts\]\(/\)$")
GALLERY_LINK_RE = re.compile(r"\[See[^\]]*\]\([^)]*\)")
# URL part balances one level of parens (same fix as MD_IMG_RE below) so a
# Sources-list link whose URL contains a literal "(...)" - e.g. a Commons
# filename like "File:Portrait_of_William_Farquhar_(c._1830).jpg" or
# "..._(1822)_by_Lieutenant_Philip_Jackson.jpg" - doesn't get truncated at
# the first ")" and leak the rest of the URL as stray trailing text. Caught
# via stage_youtube_text.py's staged Sources list on the Whampoa post
# (single stray ")") and again, worse, on the Farquhar post (truncated mid-
# URL, duplicating text after the swallowed match).
MD_LINK_RE = re.compile(r"\[([^\]]+)\]\((?:[^()]|\([^()]*\))+\)")
BOLD_RE = re.compile(r"\*\*([^*]+)\*\*")
# Single-asterisk emphasis in body prose (e.g. an italicised publication
# name, "*The Straits Times*"). Run AFTER BOLD_RE so "**bold**" is already
# gone and only lone "*" pairs remain - otherwise the trailing "*" sticks
# to the word ("Times*") and misaki can't phonemize it.
EMPHASIS_RE = re.compile(r"\*([^*\n]+)\*")
ITALIC_CAPTION_RE = re.compile(r"^\*[^*].*[^*]\*$", re.DOTALL)
# An ATX section heading ("## A counter at the post office"). These are
# reader navigation, not narration - skipped entirely (the "#" characters
# would otherwise be spelled out).
HEADING_RE = re.compile(r"^#{1,6}\s+\S")

# Raw-HTML block tags used in this codebase (floated images, charts, the
# listen widget). Whitelisted rather than matching any "<tag" generically,
# so JS/CSS content inside those blocks (e.g. "year < xMax") can't be
# mistaken for markup and thcorw off the depth count.
HTML_TAG_RE = re.compile(r"<(/?)(div|script|style|svg|audio|span|button|table|tr|td|th)\b", re.IGNORECASE)

# Words Kokoro's phonemizer (misaki) doesn't recognize and falls back to
# spelling out letter-by-letter instead of pronouncing - e.g. "Ng" (a
# Chinese surname, a syllabic nasal English can't say word-initially) came
# out as "N, G" on the fishball-noodle post. Keys match the exact casing
# as it appears in post text (misaki's lexicon lookup is case-sensitive
# unless the word is ALL CAPS); values are misaki/espeak-style IPA-ish
# phoneme strings, found by testing candidates against
# `misaki.en.G2P(british=False)` directly (e.g. borrowing the "-ing" ending
# from a known word like "sing" -> "sˈɪŋ") until the output sounds right.
# Add new entries here as they're caught, rather than guessing indefinitely
# from the doc/CLAUDE.md - always verify by ear against the real render.
# Mirror every new entry into docs/pronunciation-fixes.md too - that doc
# is a human-readable summary of this dict, not a separate source of
# truth, and the two are duplicated by design (keep them in sync by
# hand, same as the route-walk animation data described in CLAUDE.md).
PRONUNCIATION_OVERRIDES = {
    # narrated-story-videos "Moxon's Master" (2026-11-19) - Chris's ruling via Seven S10.
    "MOXON'S": "mˈɑksənz",   # all-caps title line was spelled out letter by letter
    "Lewes": "lˈuɪs",        # G. H. Lewes, "LOO-iss" (espeak gave "Looz")
    # narrated-story-videos "Flush of Gold" (2026-11-21, S29) - NOT ear-verified yet.
    "Chauvet": "ʃOvˈA",       # Victor Chauvet, French "shoh-VAY" (espeak gave "SHOH-vit")
    "Chauvet’s": "ʃOvˈAz",    # possessive (curly apostrophe, as in the text); the bare entry gave "shoh-VAY ess"
    "Chauvet's": "ʃOvˈAz",
    "Pee-lat": "pˈilæt",      # Dave's lead-dog, "PEE-lat" (guess; default stressed "pee-LAT")
    "skookum": "skˈukəm",     # Chinook Jargon "SKOO-kum" (default had the "book" vowel)
    "skookums": "skˈukəmz",
    "dassent": "dˈæsənt",     # "DASS-ent" (default stressed the second syllable)
    # narrated-story-videos "The Wit of Porportuk" (2026-11-24, S37) - NOT ear-verified yet.
    "PORPORTUK": "pˈɔɹpɔɹtˌʌk",  # all-caps title line was spelled out letter by letter; same as the default "Porportuk"
    "Mackenzies": "məkˈɛnziz",    # "the Mackenzies" (people of the river): default "MACK-en-zeez"; matches "Mackenzie"
    # narrated-story-videos "At the Earth's Core" (2026-11-27, S44) - NOT ear-verified yet.
    "Innes": "ˈɪnɪs",             # David Innes, "IN-iss" (default "inz", one syllable)
    "Abner": "ˈæbnəɹ",            # Abner Perry, "AB-ner" (default stressed the second syllable)
    "Calhoun": "kælhˈun",         # "kal-HOON" (default "KAL-hown")
    "rhamphorhynchus": "ɹˌæmfəɹˈɪŋkəs",  # "ram-for-RINK-us" (default "RAM-for-hin-chus")
    "douar": "dˈuɑɹ",             # Arab tent village, "DOO-ar" (default "dwahr")
    # "At the Earth's Core" Ep4 (2026-12-01, S65). Pellucidar and Dian are SETTLED in
    # Seven's pronunciation guide; the rest are Seven's PROPOSED forms, NOT ear-verified yet.
    "Pellucidar": "pəlˈusɪdɑɹ",   # "pel-LOO-si-dar" (default stressed the first syllable)
    "Pellucidar's": "pəlˈusɪdɑɹz",
    "Pellucidar’s": "pəlˈusɪdɑɹz",
    "Dian": "dˈiən",              # Dian the Beautiful, "DEE-an" (default "die-AN")
    "Dian's": "dˈiənz",
    "Dian’s": "dˈiənz",
    "azdyryth": "ˈæzdˌIɹɪθ",      # sea-dyryth, "AZ-dy-rith", matching dyryth "DY-rith"
    "azdyryths": "ˈæzdˌIɹɪθs",    #   (default "AZ-dir-ith")
    "Hooja": "hˈuʤɑ",             # "HOO-jah" (default ended in a schwa)
    "Hooja's": "hˈuʤɑz",
    "Hooja’s": "hˈuʤɑz",
    "Jubal": "ʤˈubæl",            # "JOO-bal" (default "JOO-bul")
    "Dacor": "dˈAkɔɹ",            # "DAY-kor" (default "DACK-er")
    "Mahar": "mˈɑhɑɹ",            # "MAH-har" (default had the "cat" vowel)
    "Mahars": "mˈɑhɑɹz",
    "Sagoth": "sˈAɡɑθ",           # "SAY-goth" (default "SAG-oth")
    "Sagoths": "sˈAɡɑθs",
    "Phutra": "fˈutɹɑ",           # "FOO-trah" (default "FUT-ruh")
    "Amoz": "ˈɑmɑz",              # "AH-moz" (default "AM-oz")
    "lidi": "lˈidi",              # "LEE-dee" (default "LID-ee")
    # Ep5 (2026-12-01, S85) - derived forms, matched to their base words; NOT ear-verified yet.
    "Maharan": "mˈɑhɑɹən",        # "MAH-har-an", matches Mahar (default had the "cat" vowel twice)
    "Sarian": "sˈɑɹiən",          # "SAH-ree-an", matches Sari SAH-ree (default "SAIR-ee-an")
    # Ep6 (2026-12-02, S86) - NOT ear-verified yet.
    "Bos": "bˈɑs",                # Latin genus of wild cattle, "BOSS" (default "BOZE")
    # Ep7 (2026-12-02, S87) - Seven's PROPOSED form, NOT ear-verified yet.
    "Ja": "ʤˈɑ",                  # Ja the Mezop, "JAH" (default "YAH": misaki read J as the German y)
    "Ja's": "ʤˈɑz",
    "Ja’s": "ʤˈɑz",
    # Ep9 (2026-12-02, S90) - derived form matched to settled Pellucidar; NOT ear-verified yet.
    "Pellucidarians": "pəlˌusɪdˈɛɹiənz",  # "pel-LOO-si-DAIR-ee-anz" (default stressed PEL- like the old Pellucidar)
    # Ep12 (2026-12-02, S94) - derived forms matched to settled Pellucidar and Amoz; NOT ear-verified yet.
    "Pellucidarian": "pəlˌusɪdˈɛɹiən",   # singular of the S90 form
    "Amozite": "ˈɑmɑzˌIt",               # "AH-moz-ite", matches Amoz AH-moz (default "AM-uh-zite")
    "Amozites": "ˈɑmɑzˌIts",
    # Force Z post (2026-11-02) - proposed by Seven pre-1.1, deployed on Chris's go-ahead; NOT ear-verified yet.
    "Kuantan": "kuˈɑːntɑːn",          # "koo-AHN-tahn" - Malay, full vowels
    "Singora": "sɪŋˈɡɔːɹə",           # "sing-GOR-uh" - old name for Songkhla
    "Tenedos": "tˈɛnɪdɑːs",           # "TEN-ih-dos" - destroyer, Greek island name
    "Kanoya": "kɑˈnoʊjə",             # "kah-NOH-yah" - Japanese air group
    "Haruki": "hɑˈɹuːki",             # Lt Haruki Iki, the wreath pilot
    "Iki": "ˈiːki",                   # "EE-kee"
    "Takumi": "tɑˈkuːmi",             # Sub Lt Takumi Kitamura, 2025 wreath-laying
    "Kitamura": "kiːtɑˈmʊɹə",         # "kee-tah-MOO-ruh"
    "Akebono": "ɑːkɛˈboʊnoʊ",         # JS destroyer Akebono
    "Fuzhou": "fˈuːdʒoʊ",             # "foo-JOH" - 2023 salvage vessel registry
    # Force Z 1.1 dry-run flags (2026-11-02) - caught before any audio; ear-verified by Chris 2026-11-02.
    "Roosevelt": "ɹˈoʊzəvˌɛlt",       # "ROH-zuh-velt"
    "Tennant": "tˈɛnənt",             # "TEN-unt" - Capt. Tennant of Repulse
    "Palliser": "pˈælɪsə",            # "PAL-iss-er" - Rear-Adm Palliser
    "Pulford": "pˈʌlfɚd",             # "PUL-ford" - Air Vice-Marshal Pulford
    "communiqués": "kəmˈjuːnɪkeɪz",   # "kuh-MYOO-nih-kayz"
    "Ng": "əŋ",  # anglicized "ung" (schwa + ng), closer to how the Chinese
                 # surname is actually said than the "ing" ending tried
                 # first - Chris confirmed by ear it's more "ung" than
                 # "ing". Applies to "Ng" and "Ng's" (misaki appends the
                 # possessive itself)
    "stung": "stˈʌŋ",  # misaki's own lexicon wrongly gives "stung" the same
                        # phonemes as "strung" (an extra "r" sound baked in,
                        # confirmed by testing both against misaki.en.G2P
                        # directly - not a post-text or code issue, an
                        # upstream dictionary bug) - caught by ear on the
                        # fishball-noodle post ("what stung was...")
    "graves": "ɡɹˈAvz",  # misaki gives plural "graves" the wrong vowel AND
                          # drops the plural entirely ("ɡɹˈɑːv", sounds like
                          # "grahv") - every other -aves word (caves, waves,
                          # saves, staves, braves, shaves) phonemizes fine
                          # ("ˈAvz"), so this looks like a lexicon entry
                          # mistakenly keyed to the Bordeaux wine region name
                          # (French pronunciation) instead of the burial-site
                          # plural. Caught by ear on the four-chopsticks post
                          # ("mass graves found around the island in 1962").
    "Graves": "ɡɹˈAvz",  # misaki has a separate capitalised gold entry, the
                          # same "grahv", used for a title-case or
                          # sentence-initial "Graves" - caught by ear on the
                          # graves-to-gardens post title ("From Graves to Gardens")
    "Kuan": "kwˈɑːn",  # unknown word (no lexicon entry) - "Kuan" as in "Lee
                        # Kuan Yew". Caught by scan_for_unknown_tokens()
                        # (the --dry-run "?" scan), not by ear - this name
                        # almost certainly recurs across other already-
                        # published posts on this blog, worth checking if
                        # any of them get re-narrated for another reason.
    "Yasukuni": "jˌasuːkˈuːni",  # unknown word (no lexicon entry) - the
                                  # Tokyo shrine. Anglicized 4-syllable
                                  # approximation (ya-soo-KOO-ni); caught by
                                  # scan_for_unknown_tokens(), not verified
                                  # by ear yet - flag if it sounds off.
    "rallied": "ɹˈalɪd",  # unknown word (no lexicon entry), even though the
                           # root "rally" phonemizes fine on its own -
                           # misaki is missing the inflected past-tense
                           # form specifically. Built from "rally"'s own
                           # root plus the regular "-ied" ending pattern
                           # (matches "carried"/"hurried"/"married").
                           # Caught by scan_for_unknown_tokens().
    "Siglap": "sˈɪɡlap",  # unknown word (no lexicon entry) - the Singapore
                           # neighbourhood. Built from "signal"'s "sig-"
                           # onset plus "lap"'s own phonemes. Caught by
                           # scan_for_unknown_tokens().
    "tapped": "tˈapt",  # unknown word (no lexicon entry) - surprising for
                         # such a common verb; "mapped" has the same gap,
                         # while "trapped"/"wrapped"/"snapped"/"clapped"/
                         # "napped" all phonemize fine, so this looks like a
                         # narrow lexicon hole for this specific inflection
                         # rather than something wrong with "-apped" in
                         # general. Built by direct analogy with those
                         # working "-apped" words. Caught by
                         # scan_for_unknown_tokens() on the Benjamin Sheares
                         # post.
    "Istana": "ɪstˈɑːnə",  # unknown word (no lexicon entry) - the
                            # President's official residence, mentioned
                            # across many posts on this blog. Anglicized,
                            # stress on the middle syllable, echoing the
                            # "-ana" ending in "banana"/"veranda". Caught by
                            # scan_for_unknown_tokens() on the Benjamin
                            # Sheares post - likely affects other posts
                            # mentioning the Istana too.
    "Kandang": "kˈandaŋ",  # unknown word (no lexicon entry) - half of
                            # "Kandang Kerbau", the historical Singapore
                            # district (and hospital) whose name means
                            # "buffalo pen" in Malay. "Kan-" borrowed from
                            # "Kandy"'s working phonemization, "-dang" from
                            # "hang"/"gang"'s "-ang" ending. Caught by
                            # scan_for_unknown_tokens() on the Benjamin
                            # Sheares post.
    "Kerbau": "kəbˈaʊ",  # unknown word (no lexicon entry) - see "Kandang"
                          # above, same place name. "Ker-" as a schwa,
                          # "-bau" borrowed from "how"/"now"'s "aʊ"
                          # diphthong. Caught by scan_for_unknown_tokens()
                          # on the Benjamin Sheares post.
    # These two are a different root cause from everything else in this
    # dict: not unknown, and not spelled out by mistake - misaki *can*
    # read them, correctly, as letters ("M-I-N-D-E-F", "F-O-F-O"), but
    # that's not how Singaporeans actually say either of them out loud.
    # Confirmed by Chris (2026-08-27): MINDEF is said as a blended word
    # ("min-def"), not spelled out - same for FOFO ("foh-foh"). Caught by
    # scan_for_letter_spelled_words(), which exists specifically for this
    # category (see its docstring) - unlike the unknown-word/symbol scan,
    # this one needs a human to confirm which letter-spelled tokens are
    # actually correct as spelled (e.g. "MRT", "CPF") vs wrong (these
    # two, and "II"/"VII" below).
    "MINDEF": "mˈɪndɛf",  # "min" (mˈɪn) + "def" (dˈɛf), stress only on
                           # the first syllable, matching the
                           # "logo"/"photo"/"hobo" two-syllable-compound
                           # stress pattern. Found on the National
                           # Service post.
    "FOFO": "fˈQfQ",  # "foe" (fˈQ) doubled, matching "logo"'s lˈQɡQ
                       # stress pattern (stress on the first syllable
                       # only). Found on the National Service post
                       # ("FOFO Hill").
    # The following 6 were all caught by scan_for_unknown_tokens() on the
    # Lim Chong Yah post - not this session's original target, but
    # surfaced anyway since the scan runs against the whole narrative,
    # not just the sentence being worked on. "Lim" in particular is worth
    # flagging: it's a common Chinese surname that appears in other posts
    # too (Lim Kim San, and Lim Peng Siang in docs/post-ideas.md), so
    # this fix likely helps narration well beyond the post that surfaced
    # it - the same pattern as "Kuan" earlier.
    "Lim": "lˈɪm",  # unknown word (no lexicon entry), even though
                     # near-identical names "Tim"/"Jim"/"dim" all
                     # phonemize fine (even "Kim" doesn't). Built by
                     # direct analogy with those.
    "Chong": "ʧˈɒŋ",  # unknown word (no lexicon entry) - built from
                       # "check"'s "ʧ" onset plus "song"/"long"/"wrong"/
                       # "gong"'s "-ong" ending.
    "Hainanese": "hˌInənˈiːz",  # unknown word (no lexicon entry), even
                                 # though "Hainan" alone phonemizes fine
                                 # (hInˈan) - the "-ese" demonym suffix is
                                 # the gap. Built by the same stress-shift
                                 # pattern "Chinese"/"Japanese"/
                                 # "Cantonese" all follow (secondary
                                 # stress on the country name, primary
                                 # stress moves to "-ese", middle syllable
                                 # reduces to a schwa).
    "Siow": "sˈW",  # unknown word (no lexicon entry) - a Chinese surname
                     # (Hokkien/Teochew romanization). Built by analogy
                     # with "how"/"now"/"cow"'s "-ow" diphthong as a
                     # single syllable rhyming with those - not verified
                     # by ear yet, flag if it sounds off (this romanized
                     # spelling could plausibly also be two syllables,
                     # "SEE-ow").
    "Nanyang": "nˌanjˈaŋ",  # unknown word (no lexicon entry) - as in
                             # Nanyang Technological University. Built
                             # from "Nan" (nˈan) + "yang" (jˈaŋ, as in
                             # yin-yang), secondary stress on the first
                             # syllable matching typical two-part
                             # Chinese-name compounds.
    "paycheck": "pˈAʧɛk",  # unknown word (no lexicon entry) - surprising
                            # for such a common compound, given "pay" and
                            # "check" both phonemize fine on their own;
                            # "daycare" has the same gap, so this looks
                            # like a narrow hole in misaki's compound-word
                            # handling rather than anything specific to
                            # payroll vocabulary. Built from "pay" + the
                            # existing "check" phonemes, stress pattern
                            # matching "payday"'s (pˈAdA).
    "paychecks": "pˈAʧɛks",  # see "paycheck" above - misaki doesn't
                              # reliably derive the plural from a fixed
                              # singular override, so both forms need
                              # their own entry.
    "Winsemius": "wɪnsˈiːmiəs",  # unknown word (no lexicon entry) -
                                  # Albert Winsemius, the Dutch economist
                                  # central to Singapore's early economic
                                  # development (likely to recur in other
                                  # posts on that topic). Anglicized:
                                  # "win" (wˈɪn) + "seem" (sˈiːm) +
                                  # "-ius" (from "genius"/"radius"'s
                                  # ending) - not verified by ear yet,
                                  # flag if it sounds off.
    "Kang": "kˈʌŋ",  # unknown word (no lexicon entry) - part of "Peng
                      # Kang Hill" on the National Service post. Chris
                      # confirmed by ear it rhymes with "hung"/"sung"/
                      # "rung" (an "-ung" vowel, not the "-ang" of
                      # "hang"/"gang" the surrounding letters suggest -
                      # verified by sending a synthesized "Peng Kang
                      # Hill" sample directly, not guessed from spelling
                      # alone).
    # "Dr Goh Keng Swee" - the economist/Deputy PM behind Jurong's
    # industrialization (likely to recur in other posts on that topic,
    # same as "Winsemius" above). All three names on the National
    # Service post; all three confirmed by ear against synthesized
    # samples, not just derived by analogy and left unverified.
    "Goh": "ɡˈQ",  # unknown word - "go"'s own vowel (as in "logo"'s
                    # "-go" ending, already used for "FOFO" above).
    "Keng": "kˈAŋ",  # unknown word - first guessed as "-ɛŋ" (matching
                      # "Sheng"/"Peng"'s working "-eng" pattern), but
                      # Chris corrected this by ear: it's actually the
                      # "cane"/"lane" vowel, not "bed"/"ten"'s - a good
                      # example of why guessing from a similar-looking
                      # name isn't reliable, only confirming by ear is.
    "Swee": "swˈiː",  # unknown word - straightforward, rhymes with
                       # "tree"/"free" plus an "sw" onset.
    # The following Malay place names are all on the National Service
    # post. First attempt at these was guessed by English-word analogy
    # and came back "mostly wrong" per Chris - standard Malay has its
    # own vowel system that doesn't map cleanly onto English vowels, so
    # guessing from spelling alone isn't reliable here the way it was
    # for Chinese-surname romanizations above. Rebuilt from real IPA
    # (Wiktionary's Malay entries where available) plus Chris's own
    # corrections by ear, not guessed a second time.
    "Pulau": "pˈuːlaʊ",  # confirmed correct by ear - matches Wiktionary
                          # IPA /ˈpulaw/ (POO-lau, stress first syllable).
    "Tekong": "təkˈɒŋ",  # no Wiktionary entry (a Singapore-specific place
                          # name) - Chris confirmed by ear: "tuh-KONG",
                          # stress on the second syllable, matching the
                          # IPA [təˈkɔŋ] he separately found.
    "Jurong": "ʤˈuːrɒŋ",  # confirmed correct by ear - matches Wiktionary
                           # IPA /dʒuːrɒŋ/ (JOO-rong). First guess used
                           # the "tour"/"poor" ʊə diphthong instead of a
                           # plain long "oo" - wrong vowel, corrected
                           # once the real IPA was checked. "Pulau" above
                           # is worth flagging the same way as "Lim"/
                           # "Istana"/"Winsemius" - it's a common word
                           # across many Singapore-history posts, not
                           # specific to this one.
    "Taman": "tˈaman",  # confirmed correct by ear. First guess
                         # ("tˈɑːmən") reduced the second syllable to a
                         # schwa, an English habit that doesn't apply to
                         # Malay - Malay keeps fuller vowels in
                         # unstressed syllables than English does. That
                         # same fix (schwa -> full "a") is what corrected
                         # the whole batch below too.
    "Bukit": "bˈuːkɪt",  # confirmed correct by ear.
    "Gombak": "ɡˈɒmbak",  # confirmed correct by ear.
    "Pasir": "pˈɑːsA",  # confirmed correct by ear - "PAH-say" (the
                         # "A" symbol is misaki's own for the "day"/"say"
                         # diphthong, not a plain "ah"). Also common
                         # across many Singapore place names (Pasir Ris,
                         # Pasir Panjang) beyond this post.
    "Laba": "lˈɑːbˌɑː",  # confirmed correct by ear - "LAH-bah", two full
                          # "ah" syllables (the second "ɑː" needed a
                          # stress mark of its own, or misaki reduced it
                          # to a schwa the same way "Taman" was wrong the
                          # first time).
    "Besar": "bəsˈɑː",  # confirmed correct by ear.
    "Kechil": "kətʃˈiːl",  # confirmed correct by ear.
    "Ris": "ɹˈɪs",  # unknown word - not actually used on the National
                     # Service post, but caught while verifying "Pasir"
                     # (as in the well-known "Pasir Ris" housing estate)
                     # and confirmed by ear, so fixed pre-emptively for
                     # whichever future post mentions it first.
    "Selabin": "sˌɜːlˈɑːbɪn",  # unknown word - one of three former
                                # kampong names on Pulau Tekong (National
                                # Service post), now repurposed as
                                # military training-area names. Confirmed
                                # by ear: "sir-LAH-bin".
    "Permatang": "pˌəmˌɑːtˈɑːŋ",  # unknown word - see "Selabin" above,
                                   # same context. Confirmed by ear:
                                   # "per-mah-tahng".
    "Sanyongkong": "sˌɑːnjˌɒŋkˈɒŋ",  # unknown word - see "Selabin"
                                      # above, but a different origin:
                                      # per Wikipedia, this was a Chinese
                                      # settlement (rubber-plantation era),
                                      # not a Malay kampong like the other
                                      # two - which likely explains why
                                      # the name doesn't follow standard
                                      # Malay phonetics. Confirmed by ear:
                                      # "sahn-yohng-kohng".
    "tri-service": "trˌIsˈɜːvɪs",  # unknown word (no lexicon entry for
                                    # the hyphenated compound), even
                                    # though "tri-" and "service" both
                                    # phonemize fine separately (matches
                                    # "try"/"triangle"/"tricycle"'s "tɹˈI"
                                    # onset). Ordinary English gap, not
                                    # Malay/Chinese like the entries
                                    # above.
    "outgrown": "ˌWtɡɹˈQn",  # unknown word (no lexicon entry for the
                              # compound), even though "out" and "grown"
                              # both phonemize fine separately - the same
                              # kind of narrow compound-word gap as
                              # "paycheck"/"daycare" above.
    "portering": "pˈɔːtəɹɪŋ",  # unknown word (no lexicon entry), even
                                # though "porter" phonemizes fine on its
                                # own. Built from "porter" (pˈɔːtə) plus
                                # the regular "-ering" pattern from
                                # "catering"/"watering" (restores the
                                # linking "r" before the vowel-initial
                                # "-ing", same non-rhotic-linking rule
                                # those words already follow). Found on
                                # the silver-generation post.
    "majie": "mˈɑːʤɛ",  # unknown word (no lexicon entry) - 妈姐/媽姐, the
                         # Cantonese domestic-servant term on the amah post.
                         # "MAH-jeh": "ma" (mˈɑː, "father"/"spa" vowel) +
                         # "jie" as "jeh" (ʤɛ), following the Cantonese
                         # reading (姐 = ze2) and the variant spelling
                         # "mahjeh" - not the Mandarin-pinyin "jiě"/"jay".
                         # Confirmed by Chris (2026-08-28).
    "Jetstar": "ʤˈɛtstɑː",  # unknown word (no lexicon entry) - the budget
                              # airline, on the travel-bug post. "jet"
                              # (ʤˈɛt) + "star" (stɑː), stress on the first
                              # syllable, the same compound-word gap as
                              # "paycheck"/"outgrown" above.
    "phrasebook": "fɹˈAzbʊk",  # unknown word (no lexicon entry) - "phrase"
                                # (fɹˈAz, "A" = the "day"/"say" diphthong)
                                # + "book" (bʊk). Same compound gap.
                                # Travel-bug post.
    "Changi": "ʧɑːŋˈiː",  # unknown word (no lexicon entry) - the Singapore
                           # airport/district, appears across many posts on
                           # this blog. "chah-NGEE": "ch" onset + "ah"
                           # (ɑː) + "-ngee" with the /ŋ/ of "singer" (not a
                           # hard /ndʒ/), stress on the second syllable, long
                           # "ee". Confirmed by Chris by ear (2026-08-28),
                           # picked from three synthesized samples - the
                           # first-syllable-stress reading was the other
                           # main candidate.
    "topline": "tˈɒplIn",  # unknown word (no lexicon entry) - "top" + "line",
                            # both phonemize fine alone (same compound gap as
                            # "phrasebook"/"outgrown"). "TOP-line", stress on
                            # the first syllable, "line" as /laɪn/. The
                            # ageism-gap post.
    "Tsao": "tsˈW",  # unknown word (no lexicon entry) - the Tsao Foundation,
                      # one of the three partners in the ageism-gap post's
                      # 2023 employer survey. Chinese surname 曹, anglicized
                      # "TSOW" (rhymes with "how"/"now"). Confirmed by Chris
                      # by ear (2026-08-28) over "chow" (ʧˈW) and "zow" (zˈW).
    # The CV noun. misaki's "resume" entry is the VERB reading
    # (ɹɪzjˈuːm, "re-ZYOOM", as in "operations resumed"), and a plain
    # PRONUNCIATION_OVERRIDES entry can't tell noun from verb. Instead,
    # ABBREVIATION_EXPANSIONS rewrites the *noun* "resume"/"resumes" to
    # the accented "résumé"/"résumés" (only in a determiner context /
    # always for the plural), and misaki has no entry for those accented
    # forms - so these overrides supply the "REH-zoo-may" reading while
    # the bare verb "resume" is never touched. Confirmed by Chris on the
    # ageism-gap post ("putting together a resume").
    "résumé": "ɹˈɛzuːmA",
    "résumés": "ɹˈɛzuːmAz",
    "passersby": "pˈɑːsəzbI",  # unknown word (no lexicon entry) - "passers"
                                # (pˈɑːsəz) + "by" (bI), both phonemize fine
                                # alone, same compound gap as "phrasebook".
                                # The fine-city post.
    "plainclothes": "plˈAnklQðz",  # unknown word (no lexicon entry) -
                                    # "plain" (plˈAn) + "clothes" (klˈQðz),
                                    # dropping the second stress. Fine-city
                                    # post ("plainclothes NEA officers").
    "quo": "kwˈQ",  # unknown word (no lexicon entry) - Latin, only ever
                     # seen in "status quo". "kwoh" (/kwəʊ/). Fine-city post.
    "Tharman": "tˈɑːmən",  # unknown word (no lexicon entry) - Tharman
                            # Shanmugaratnam (former DPM, now President).
                            # Tamil name, hard "T" (not "th"/θ): "TAH-mun".
                            # Confirmed by Chris by ear (2026-08-29).
    "Shanmugaratnam": "ʃˌɑːnmʊɡəɹˈatnəm",  # unknown word (no lexicon
                            # entry) - "shahn-moo-guh-RAT-nam", stress on
                            # "rat" (Tamil ratnam, "jewel"). Picked by
                            # Chris by ear from three samples (2026-08-29);
                            # a hard Tamil name that people say slightly
                            # differently anyway, so "close enough" is the
                            # bar, not one canonical reading.
    "codenames": "kˈQdnAmz",  # unknown word (no lexicon entry) - "code" +
                               # "names", same compound gap as "phrasebook".
                               # Tekong post.
    # Malay / Chinese kampong names on Pulau Tekong (the tekong post),
    # the same batch pattern as the Malay place names on the National
    # Service post - "San Yong Kong" is written as three words here, so
    # "Yong"/"Kong" need their own entries even though the NS post has
    # "Sanyongkong" as one word. Reviewed by Chris by ear (2026-08-29):
    # all clear enough for the listener, no changes.
    "Yong": "jˈɒŋ",         # "yong", rhymes with "song" (cf. Sanyongkong)
    "Kong": "kˈɒŋ",         # "kong", as in "Hong Kong"
    "Batu": "bˈɑːtuː",      # Malay "stone" - "BAH-too"
    "Koyok": "kˈQjɒk",      # "KOH-yok" (Kampong Batu Koyok)
    "Merah": "mˈɛrɑː",      # Malay "red" - "MEH-rah" (Pasir Merah)
    "Sungei": "sˈʊŋaɪ",     # Malay "river" (old spelling) - "SOONG-eye"
    "Belang": "bˈɛlaŋ",     # Malay "striped" - "BEH-lang"
    "Ayer": "ˈaɪə",         # Malay "water" (old spelling) - "EYE-yer"
    "Samak": "sˈɑːmak",     # "SAH-mak" (Ayer Samak)
    "Pengkalan": "pəŋkˈɑːlan",  # Malay "jetty" - "peng-KAH-lan"
    "Pakau": "pˈɑːkaʊ",     # "PAH-kow" (Pengkalan Pakau)
    "ex-gratia": "ˌɛksɡɹˈAʃə",  # Latin legal phrase, misaki keeps it as one
                                # token and can't phonemize "-gratia".
                                # "eks-GRAY-shuh" - the standard anglicized
                                # legal reading. Christmas Island post.
    # Abdul Hamid Jumat - Singapore's Acting Chief Minister in 1958, the
    # one who told the Assembly Christmas Island "was asked to administer
    # it and nothing more". Malay/Arabic name misaki spells out.
    "Abdul": "ˈabdʊl",      # "AB-dool"
    "Hamid": "hɑːmˈiːd",    # "hah-MEED"
    "Jumat": "dʒʊmˈat",     # "joo-MAT"
    # Tan Tock Seng post - a batch of 1840s Singapore proper nouns misaki
    # spells out. Chinese-surname romanizations (Tock/Seng/Chan/Kim) built
    # by the same analogy pattern as Lim/Chong/Goh/Keng above; Malay place
    # names (Tanjong/Pagar/Telok/Serangoon) and the person-name Balestier
    # from Wiktionary/Wikipedia IPA plus the "keep full unstressed vowels"
    # rule that fixed the earlier Malay batches. Several of these are very
    # common across Singapore-history posts (Stamford, Serangoon, Telok
    # Ayer, Tanjong Pagar, Balestier), like Istana/Changi/Pulau above.
    "Stamford": "stˈamfəd",   # "STAM-fuhd" - Stamford Raffles
    "Tock": "tˈɒk",           # rhymes with "clock"/"dock" - Tan Tock Seng
    "Seng": "sˈɛŋ",           # "-eng" (ɛŋ) pattern, cf. Peng/Sheng
    "Tanjong": "tˈandʒɒŋ",    # "TAN-jong" (Tanjong Pagar)
    "Pagar": "pɑːɡˈɑː",       # "pah-GAR", stress on the second syllable
    "Butterworth": "bˈʌtəwəθ",  # "BUTTER-wuhth" - Governor William Butterworth
    "Huay": "hwˈA",           # "hway", rhymes with "way" (Hokkien Huay Kuan)
    "Thian": "tˈiːɛn",        # "TEE-en", hard T not "th"/θ (Thian Hock Keng)
    "Telok": "tˈɛlɒk",        # "TEH-lok" (Telok Ayer); Malay [təloʔ]
    "Chan": "ʧˈɑːn",          # "chahn" - Cham Chan Sang
    "Kim": "kˈɪm",            # rhymes with "him"/"dim" - Tan Kim Ching
    "Serangoon": "sˌɛrəŋɡˈuːn",  # "seh-rang-GOON"
    "Balestier": "bəlˈɛstɪə",   # "buh-LESS-teer" - after Joseph Balestier
    # Satay Club post - a batch of Singapore place / person names misaki
    # spells out. Several recur widely (Geylang, Dhoby Ghaut, Prinsep,
    # Nicoll, Bahru). Ear-review samples in scratch/satay-club-samples/.
    "Hoi": "hˈɔɪ",            # "hoy" (Hoi How Road, off Beach Road)
    "Dhoby": "dˈQbi",         # "DOH-bee" (Dhoby Ghaut; from Hindi dhobi)
    "Ghaut": "ɡˈɔːt",         # "gawt" (Dhoby Ghaut) - from "ghat"
    "Prinsep": "pɹˈɪnsɛp",    # "PRIN-sep" (Prinsep Street)
    "Elizabeth": "ɪlˈɪzəbəθ", # "ih-LIZ-uh-buth" (Queen Elizabeth Walk)
    "Nicoll": "nˈɪkəl",       # "NIK-uhl", like "nickel" (Nicoll Highway)
    "Saiful": "sˈaɪfʊl",      # "SY-fool" (Encik Saiful bin Haji Juwahir)
    "Juwahir": "dʒʊwˈɑːhɪə",  # "joo-WAH-hir"
    "Geylang": "ɡˈeɪlʌŋ",     # "GAY-lung" - second syllable is the "hung"/
                              # "sung" vowel, not "hang"/"gang" (per Chris,
                              # same correction pattern as "Kang" above).
                              # Geylang Serai, Geylang Bahru
    "Bahru": "bˈɑːruː",       # "BAH-roo" - Malay "new" (Geylang Bahru)
    "saté": "sɑːtˈeɪ",        # "sah-TAY" - the Dutch/Indonesian spelling of
                              # satay, used in the post as a menu term
    # Japanese Garden (Seiwaen) post - Japanese proper nouns / terms plus a
    # few ordinary English gaps. The Japanese readings are romaji-to-English
    # approximations; ear-review samples in scratch/japanese-garden-samples/.
    "dammed": "dˈamd",        # unknown word - misaki has "damned" (dˈamd)
                              # but not the past tense of "to dam"; same sound
    "masterplan": "mˈɑːstəplˌan",  # unknown compound - "master" + "plan",
                              # same gap as "phrasebook"/"paycheck"
    "Sentosa": "sɛntˈQsə",    # "sen-TOH-suh" - the resort island; common
                              # across many Singapore posts
    "Sentosa's": "sɛntˈQsəz",
    "Seiwaen": "sˈeɪwɑːɛn",   # 清和園 - "SAY-wah-en", the garden's name
    "Kinsaku": "kˈɪnsɑːkuː",  # 金作 - "KIN-sah-koo" (Kinsaku Nakane)
    "Nakane": "nɑːkˈɑːneɪ",   # 中根 - "nah-KAH-nay", the landscape architect
    "Nakane's": "nɑːkˈɑːneɪz",
    "Muromachi": "mˌʊrəmˈɑːtʃi",   # 室町 - "moo-roh-MAH-chee" (art period)
    "Momoyama": "mˌQmQjˈɑːmə",     # 桃山 - "moh-moh-YAH-mah" (art period)
    "karesansui": "kˌarɛsˈansuːi",  # 枯山水 - "kah-reh-SAHN-soo-ee", dry
                              # rock garden
    # National symbols post - names of the people and the anthem behind
    # the 1958-66 flag/anthem/pledge scramble. Ear-review samples in
    # scratch/national-symbols-samples/.
    "Toh": "tˈQ",             # 杜 - "toh", rhymes with "go" (Toh Chin Chye)
    "Chin": "ʧɪn",            # de-stressed: misaki's native "Chin" (ʧˈɪn)
                              # made the middle of "Toh Chin Chye" pop;
                              # the name should read flat, three even
                              # syllables (per Chris). "chin" the body
                              # part doesn't appear in these posts
    "Chye": "tʃˈaɪ",          # "chai", rhymes with "eye" (Toh Chin Chye)
    "Zubir": "zˈuːbɪə",       # "ZOO-bir" - the composer Zubir Said
    "Saeed": "sɑːˈiːd",       # "sah-EED" - "Said" the surname (misaki reads
                              # the raw word as English "said"); an
                              # ABBREVIATION_EXPANSIONS rule rewrites
                              # "Zubir Said" -> "Zubir Saeed" so this fires
    "Majulah": "mˈɑːdʒʊlɑː",  # Malay "advance/onward" - "MAH-ju-lah",
                              # stress on the first syllable (per Chris),
                              # middle "ju" short and unstressed
    "Singapura": "sˌɪŋɡəpˈuːrɑː",  # Malay for Singapore - "sing-ga-POO-ra"
    "Yusof": "jˈuːsɒf",       # "YOO-sof" - Yusof bin Ishak, first president
    "Ishak": "ɪshˈɑːk",       # "is-HAHK" - audible /h/ between the
                              # syllables (per Chris), not "ish-AHK"
    "Rajaratnam": "rˌɑːdʒɑːɹˈatnəm",  # "rah-jah-RAT-nam" - S. Rajaratnam.
                              # Second syllable is a full "jah" (dʒɑː);
                              # a schwa there voiced as "joo". "-ratnam"
                              # as in Shanmugaratnam above
    "expelled": "ɪkspˈɛld",   # unknown, though "expel" (ɪkspˈɛl) works
    "namable": "nˈAməbᵊl",    # variant spelling of "nameable" (which works)
    # Japanese Surrendered Personnel post - postwar Singapore place names
    # and a couple of ordinary English gaps. Ear-review samples in
    # scratch/jsp-samples/.
    "Keppel": "kˈɛpəl",       # "KEP-uhl" - Keppel Harbour
    "Seletar": "sˌɜːlˈiːtɑː",  # "sir-LEE-tar" (per Chris) - Seletar naval base/town
    "Klang": "klˈaŋ",         # "clang" - Klang, Selangor (per Chris: rhymes with clang)
    "Tengah": "tˈɛŋɑː",       # "TENG-ah" - RAF Tengah / Tengah town
    "Rayman": "rˈeɪmən",      # "RAY-man" - the 1947 Singapore Municipal President
    "banned": "bˈand",        # unknown, though "ban"/"banning" work - same
                              # narrow inflection gap as "dammed"/"expelled"
    "Dilwara": "dɪlwˈɑːrə",   # "dil-WAH-ra" - the troopship HMT Dilwara
    # Post Office Savings Bank post. Ear-review samples in scratch/posb-samples/.
    "schoolchildren": "skˈuːltʃˌɪldrən",  # compound gap (cf. paycheck/outgrown)
    "Kuala": "kwˈɑːlɑː",      # "KWAH-lah" (per Chris) - Kuala Lumpur
    "Lumpur": "lˈuːmpɔː",     # "LOOM-por" (per Chris) - Kuala Lumpur
    "non-romanised": "nˌɒnrˈQmənaɪzd",  # "non-ROH-man-ized" scripts
    "Chok": "tʃˈɒk",          # "chock" - Tan Chok Kian, first POSB chairman
    "Kian": "kˈiːɛn",         # "KEE-en" - not ear-verified yet
    "Hu": "hˈuː",             # "hoo" - Finance Minister Richard Hu
    "POSBank": "pˈQsbaŋk",    # "POHSS-bank" (per Chris: rhymes with "Post Bank",
    "POSBank's": "pˈQsbaŋks",  # not spelled out P-O-S) - the 1990-98 name
    # Yaohan / Japanese department stores post. Ear-review samples in
    # scratch/yaohan-samples/. Store and place names Singaporeans say
    # daily - leads only, flag any that sound off.
    "Yaohan": "jˈaʊhɑːn",     # "YOW-hahn" (ヤオハン)
    "Yaohan's": "jˈaʊhɑːnz",
    "Isetan": "ˌiːsˈeɪtan",   # "ee-SAY-tan" (伊勢丹, per Chris)
    "Isetan's": "ˌiːsˈeɪtanz",
    "Daimaru": "dˈaɪmɑːruː",  # "DIE-mah-roo" (大丸)
    "Sogo": "sˈQɡQ",          # "SOH-goh" (そごう)
    "Takashimaya": "tˌɑːkəʃiːmˈɑːjə",   # "tah-kah-shee-MAH-ya" (髙島屋)
    "Takashimaya's": "tˌɑːkəʃiːmˈɑːjəz",
    "Mitsuwa": "mɪtsˈuːwə",   # "mit-SOO-wa" (ミツワ)
    "Jusco": "dʒˈʌskQ",       # "JUSS-koh" (ジャスコ)
    "Donki": "dˈɒŋki",        # "DONG-kee" - the ドンキ of Don Don Donki
    "Kazuo": "kˈɑːzuːQ",      # "KAH-zoo-oh" - Kazuo Wada
    "Wada": "wˈɑːdə",         # "WAH-da"
    "Ryohei": "riˈQheɪ",      # "ree-OH-hay" - Ryohei Wada, founder
    "Katsu": "kˈatsuː",       # "KAT-soo" - Katsu Wada
    "Atami": "ɑːtˈɑːmi",      # "ah-TAH-mee" - the town Yaohan started in
    "Seicho-no-Ie": "sˈeɪtʃQnQˌiːˈeɪ",  # "SAY-cho-no-EE-eh" (生長の家)
    "depachika": "dˌɛpətʃˈiːkə",   # "deh-puh-CHEE-kuh" (デパ地下) - basement food hall
    "Katong": "kˈɑːtɒŋ",      # "KAH-tong" - the Singapore district
    "Thomson": "tˈɒmsən",     # "TOM-sun" - Thomson Road / Thomson Plaza
    "Timah": "tˈiːmɑː",       # "TEE-mah" - Bukit Timah ("Bukit" already above)
    "Havelock": "hˈavlɒk",    # "HAV-lock" - Havelock Road
    "Liang": "liˈaŋ",         # "lee-ANG" - Liang Court
    "Ngee": "ŋˈiː",           # "ngee" (/ŋ/ onset) - Ngee Ann City
    "Ann": "ˈɑːn",            # "ahn" - the "Ann" of Ngee Ann (not the name "Ann")
    "Hong": "hˈɒŋ",           # "hong" - Hong Kong ("Kong" already phonemizes)

    # Aw brothers / Tiger Balm post. Ear-review samples in
    # scratch/aw-brothers-*/. Khiaw and Lianhe picked by Chris (2026-09-01);
    # the rest are single-obvious-reading proper nouns plus two plain
    # English words misaki has no lexicon entry for ("rigged", "Disneyland").
    "Chu": "tʃˈuː",           # "choo" - Aw Chu Kin, the father
    "Eng": "ˈɛŋ",             # "eng" (as in England) - Eng Aun Tong
    "Aun": "ˈɑːn",            # "ahn" - Eng Aun Tong (same as "Ann" above)
    "Neil": "nˈiːl",          # "neel" - Neil Road
    "Chung": "tʃˈʊŋ",         # "choong" - Chung Khiaw Bank
    "Khiaw": "kjˈaʊ",         # "kyow" - Chung Khiaw Bank (per Chris)
    "Panjang": "pandʒˈaŋ",    # "pan-JANG" - Pasir Panjang ("Pasir" already above)
    "Kwong": "kwˈɒŋ",         # "kwong" - Ho Kwong Yew, the villa's architect
    "Deco": "dˈɛkəʊ",         # "DECK-oh" - Art Deco
    "Cheng": "tʃˈɛŋ",         # "cheng" - Aw Cheng Chye ("Chye" already above)
    "Cho": "tʃˈəʊ",           # "choh" - Wee Cho Yaw
    "Lianhe": "liˌɛnhˈʌ",     # "lee-en-HUH" - Lianhe Zaobao (per Chris)
    "Zaobao": "dzaʊbˈaʊ",     # "dzow-BOW" - Lianhe Zaobao
    "rigged": "ɹˈɪɡd",        # plain English word, no misaki lexicon entry
    "Disneyland": "dˈɪznilˌand",  # plain English word, no misaki lexicon entry

    # Malaysian railway-land post. Singapore/Malaysia place and personal
    # names plus "initialled" (a plain English word misaki lacks). Malay
    # words: Keretapi Tanah Melayu, Khazanah Nasional, the ministers' names.
    "Shenton": "ʃˈɛntən",         # "SHEN-tun" - Shenton Way
    "Maclaren": "məklˈarən",      # "muh-KLARR-en" - Swan and Maclaren
    "Cecil": "sˈɛsɪl",            # "SESS-il" - Sir Cecil Clementi
    "Clementi": "kləmˈɛnti",      # "kluh-MEN-tee" - the Singapore locality
    "Keretapi": "kˌɛrətˈɑːpi",    # "keh-ruh-TAH-pee" (Malay)
    "Tanah": "tˈɑːnə",            # "TAH-nah" (Malay)
    "Melayu": "məlˈɑːjuː",        # "muh-LAH-yoo" (Malay)
    "initialled": "ɪnˈɪʃəld",     # plain English word, no misaki entry
    "Daim": "dˈaɪm",              # "dime" - Daim Zainuddin
    "Zainuddin": "zˌaɪnʊdˈiːn",   # "zai-noo-DEEN"
    "Mahathir": "mˌɑːhɑːtˈɪə",    # "mah-hah-TEER" - Mahathir Mohamad
    "Mohamad": "mɔːhˈaməd",       # "moh-HA-mad"
    "Kranji": "krˈandʒi",         # "KRAN-jee"
    "Hsien": "sjˈɛn",             # one syllable, "syen", per Chris - Lee Hsien Loong
    "Loong": "lˈɒŋ",              # "long" (rhymes with "song"), per Chris - Lee Hsien Loong
    "Najib": "nɑːdʒˈiːb",         # "nah-JEEB" - Najib Razak
    "Razak": "rɑːzˈɑːk",          # "rah-ZAK"
    "Khazanah": "kˌɑːzɑːnˈɑː",    # "kah-zah-NAH" - Khazanah Nasional
    "Nasional": "nˌɑːsjɒnˈɑːl",   # "nah-syoh-NAL" (Malay for "national")
    "Temasek": "tˈɛməsɛk",        # "TEM-uh-sek"
    "Rochor": "rˈəʊtʃɔː",         # "ROH-chor" - Ophir-Rochor
    "Ibrahim": "ˈɪbrəhiːm",       # "IB-rah-heem" - Sultan Ibrahim Iskandar
    "Iskandar": "ɪskˈandɑː",      # "iss-KAN-dar"
    "Chagar": "tʃˈɑːɡɑː",         # "CHAH-gar" - Bukit Chagar

    # Pan-Electric 1985 stock-exchange post. Personal/company/place names,
    # a Malay road name, one financial acronym said as a word, plus a
    # couple of plain English words misaki has no lexicon entry for
    # ("diversified"). Caught by the --dry-run scans.
    "Koon": "kˈuːn",              # "koon" - Tan Koon Swan (recurs 5x in the post)
    "Tham": "tˈɑːm",              # "tarm" - Peter Tham (surname 谭), rhymes with "calm"
    "Frimatic": "frˈɪmatɪk",      # "FRIH-mat-ic" - defunct French fridge brand.
                                   # Picked by Chris by ear (2026-09-02) from 3
                                   # samples in scratch/three-days-stock-exchange-shut-1985-frimatic/
                                   # (over #2 "FRY-mat-ic" frˈaɪmatɪk and
                                   # #3 "free-MAT-ic" friːmˈatɪk).
    "Kahlenberg": "kˈɑːlənbɜːɡ",  # "KAH-len-berg" - Ernest Kahlenberg, the founder
    "Arang": "ˈɑːraŋ",            # "AH-rang" - Kampong Arang Road (Malay: charcoal)
    "diversified": "daɪvˈɜːsɪfaɪd",  # plain English word, no misaki lexicon entry
    "Selco": "sˈɛlkəʊ",           # "SEL-koh" - the marine-salvage subsidiary
    "Acma": "ˈakmə",              # "AK-muh" - the electrical-goods maker it merged with
    "Sek": "sˈɛk",                # "sek" - Chan Sek Keong (later Chief Justice)
    "Keong": "kiˈɒŋ",             # "kee-ONG" - Chan Sek Keong
    "CLOB": "klˈɒb",              # "clob" (rhymes with "job"), per Chris - Central
                                   # Limit Order Book; said as a word, not spelled out

    # Jalan Payoh Lai / Kangkar / Montfort / Nativity Church post. This
    # post's narration predates the pronunciation-fix process, so its full
    # --dry-run flagged 27 sentences at once (a large batch, like the
    # National Service / Tan Tock Seng / Yaohan posts). Teochew and Malay
    # place names around old Hougang, a French priest's and a French
    # saint's name, plus two ordinary compound-word gaps ("backlane",
    # "Neo-Gothic"). Chris grew up in this exact area (born 1960 on Jalan
    # Payoh Lai); he confirmed every lead below by ear (2026-09-03) from
    # samples in scratch/jalan-payoh-lai-kangkar-montfort-nativity-church-pronunciation/
    # ("ur default choices are excellent") - no corrections.
    "Jalan": "dʒˈalan",           # Malay "road" - "JAH-lan", matches Wiktionary
                                   # Malay IPA /ˈdʒalan/ (first-syllable stress).
                                   # Recurs across many Singapore posts.
    "Payoh": "pɑːjˈəʊ",           # "pah-YOH" (as in Toa Payoh)
    "Lai": "lˈaɪ",                # "lie" - the surname / third word of Jalan Payoh Lai
    "Kangkar": "kˈʌŋkɑː",         # Teochew 港脚 "foot of the river" - "KUNG-kah":
                                   # first syllable rhymes with "Kung", stress on
                                   # it. Chris picked this by ear (2026-09-03) over
                                   # the "kang-KAH" / hang-vowel guesses - the
                                   # English-analogy readings sounded "Western" to
                                   # him. (Note: he hears "Aukang" with the
                                   # ordinary "-kang" vowel, so the two aren't
                                   # forced to match.)
    "kangkars": "kˈʌŋkɑːz",       # plural - misaki won't derive it from the singular
    "kangchu": "kˈaŋtʃuː",        # 港主 (the plantation jungle-clearing system) -
                                   # "KANG-choo". Shares the 港 with Kangkar but
                                   # Chris deliberately keeps them different: an
                                   # academic term taken from written Mandarin
                                   # stays close to Mandarin, whereas a name the
                                   # local population absorbed (Kangkar) picks up
                                   # the vernacular shift. "It's ok for less
                                   # common words to sound different" (2026-09-03).
    "Hougang": "hˈaʊɡaŋ",         # Mandarin reading of "Au Kang" - "HOW-gang".
                                   # Recurs across many Singapore posts.
    "Aukang": "ˈaʊkaŋ",           # Teochew "Au Kang" as one word - "OW-kang"
    "Au": "aʊ",                   # "ow" - standalone in the quoted "Au Kang"
    "Montfort": "mˈɒntfət",       # the school (and St Louis de Montfort) - British
                                   # non-rhotic "MONT-f't". Recurs 9x in this post.
    "backlane": "bˈaklAn",        # plain English compound, no misaki entry - "back"
                                   # + "lane" (same gap as "paycheck"/"phrasebook")
    "Neo-Gothic": "nˌiːəʊɡˈɒθɪk", # hyphenated compound, no misaki entry -
                                   # "nee-oh-GOTH-ic"
    "Ambroise": "ˈambrwɑːz",      # French given name (Fr. Ambroise Maistre) -
                                   # anglicized "AHM-brwahz"
    "Maistre": "mˈɛstrə",         # French surname - anglicized "MESS-truh" (French /mɛstʁ/)
    "Marie": "mərˈiː",            # "muh-REE" - in "St Louis Marie Grignion de Montfort"
    "Grignion": "ɡrˈiːnjɒn",      # French /ɡʁiɲɔ̃/ - anglicized "GREEN-yon"
    "de": "də",                   # "duh" - the French particle in "de Montfort"
    "Punggol": "pˈɒŋɡəʊl",        # "PONG-gohl" - matches Wikipedia IPA /ˈpɒŋɡoʊl/
                                   # (first-syllable stress)
    "Wak": "wˈɑːk",               # Malay/Javanese term of address - "wahk" (Kampong
                                   # Wak Sumang)
    "Sumang": "sˈuːmaŋ",          # "SOO-mang" (Kampong Wak Sumang)

    # Pineapple-kings post ("When Singapore Led the World in Canned
    # Pineapple"). The three towkays plus place / person names misaki
    # spells out. "Kong" / "Kee" / "Nee" / "Soon" / "Rochor" already have
    # entries or phonemize fine; these are the gaps. Ear-check samples for
    # the local names (Sembawang, Yishun, Skudai) and Kempeitai in
    # scratch/singapore-canned-pineapple-kings-pronunciation/.
    "Kah": "kˈɑː",                # "kah" (rhymes with "spa") - Tan Kah Kee
    "Tye": "tˈaɪ",                # "tie" - Tan Tye, the earliest pineapple king
    "Sembawang": "sɛmbˈawaŋ",     # "sem-BAH-wang" - Malay, full vowels (not
                                   # schwa'd). Confirmed by Chris by ear (2026-09-04)
    "Yishun": "jˈiːʃʊn",          # "YEE-shun" - Mandarin reading of Nee Soon.
                                   # Confirmed by Chris by ear (2026-09-04)
    "Skudai": "skˈuːdaɪ",         # "SKOO-dye" - the Johor town. Confirmed by
                                   # Chris by ear (2026-09-04)
    "Bastiani": "bˌastiˈɑːni",    # "bas-tee-AH-nee" - J. P. Bastiani, the
                                   # Corsican-Italian cannery owner
    "Yat-sen": "jˌatsˈɛn",        # "yaht-SEN" - Sun Yat-sen (misaki appends
                                   # the "'s" possessive itself)
    "Kempeitai": "kˌɛnpeɪtˈaɪ",   # "ken-pay-TIE" - the wartime Japanese
                                   # military police. Chris corrected the
                                   # consonant by ear from all three samples'
                                   # "m": "sounds more accurate that way"
                                   # (2026-09-04) - kept even after finding
                                   # that Japanese ん actually assimilates to
                                   # [m] before a bilabial (p/b/m), which is
                                   # why the older English military-history
                                   # spelling is "Kempeitai" and not modern
                                   # Hepburn's "Kenpeitai"; Chris's explicit
                                   # call, "ken" over the more phonetically
                                   # faithful "kem"
    "Kempeitai's": "kˌɛnpeɪtˈaɪz",  # misaki won't derive the possessive here
    "Xiamen": "ʃjˈɑːmˌɛːn",       # "SHYAH-mehn" - Xiamen University, Tan Kah
                                   # Kee's second institution. Closer to
                                   # Mandarin Xiamen/厦门 than the default
                                   # reading, which came out as "char-men"/
                                   # "shaa-muhn". Two rounds of samples: round
                                   # 1 (plain "ɛn") had the second syllable
                                   # rushed regardless of stress placement;
                                   # adding a length mark on that vowel fixed
                                   # it. Confirmed by Chris by ear (2026-09-04)
                                   # from scratch/singapore-canned-pineapple-
                                   # kings-pronunciation/

    # Wild-tigers post ("When Singapore Had Wild Tigers"). Old place
    # names, the 1928/1930 hunting party's names, and a batch of plain
    # English / anglicised words misaki has no lexicon entry for.
    # "Kang" / "Chu" / "Bukit" / "Timah" / "Serangoon" / "Sungei" /
    # "Pulau" / "Sembawang" already covered above.
    "Choa": "tʃwˈɑː",             # "chwah" (one syllable) - Choa Chu Kang.
                                   # Confirmed by Chris by ear (2026-09-05)
    "Rangong": "raŋɡˈɒŋ",         # "rang-GONG" - Rangong Road, the old name
                                   # for Serangoon Road; the etymological root
                                   # of "Serangoon" (sˌɛrəŋɡˈuːn) above
    "Tian": "tjˈɛn",              # "tyen" (one syllable) - Tan Tian Quee, the
                                   # 1928 hunt's leader. Chris by ear (2026-09-05)
    "Quee": "kwˈiː",              # "kwee" (rhymes with "wee") - Tan Tian Quee.
                                   # Chris by ear (2026-09-05)
    "Mui": "mˈuːi",               # "MOO-ee" - Tan Ah Mui, the 1928 shooter.
                                   # Chris by ear (2026-09-05)
    "Mahally": "məhˈɑːli",        # "muh-HAH-lee" - the tracker named in the
                                   # NAS record of both hunts. Chris by ear
                                   # (2026-09-05); origin unclear, this is a
                                   # best-guess reading
    "Ong": "ˈɒŋ",                 # "ong" (rhymes with "song") - Ong Kim Hong,
                                   # who shot the last tiger in 1930
    "Buloh": "bˈuːloʊ",           # "BOO-loh" - Sungei Buloh (Malay, "bamboo"),
                                   # stress on the first syllable. Chris by ear
                                   # (2026-09-05)
    "Ubin": "ˈuːbɪn",             # "OO-bin" - Pulau Ubin (Malay, "tile")
    "Billiard": "bˈɪljəd",        # plain English, no misaki entry - "BIL-yəd"
    "McGowan": "məɡˈaʊən",        # "mə-GOW-ən" - Charles McGowan Phillips
    "McNair": "məknˈɛə",          # "mək-NAIR" - J. F. A. McNair
    "Robertson": "rˈɒbətsən",     # "ROB-ət-sən" - Robertson Quay
    "recolonised": "rˌiːkˈɒlənaɪzd",  # plain English, no misaki entry
    "Saltwater": "sˈɔːltwɔːtə",   # compound, no misaki entry - "SALT-waw-tə"
    "euthanised": "jˈuːθənaɪzd",  # plain English, no misaki entry - "YOO-thə-nized"
    # Coney Island post batch (2026-09-08):
    "Ghulam": "ɡuˈlɑːm",          # "ghu-LAHM" - Ghulam Mahmood, the 1950 buyer
                                   # of Coney Island. Urdu/Arabic origin; he
                                   # was a local Indian/Muslim businessman, so
                                   # the origin-language reading (hard g,
                                   # stress 2nd, long aa) is closest. Chris by
                                   # ear (2026-09-08)
    "Mahmood": "mɑːˈmuːd",        # "mah-MOOD" - Ghulam Mahmood; Arabic origin,
                                   # stress 2nd syllable. Chris by ear
                                   # (2026-09-08)
    "Ferris": "fˈɛrɪs",           # plain English, no misaki entry - "FERR-iss"
                                   # (Ferris wheel)
    "verandah": "vərˈandə",       # plain English, no misaki entry -
                                   # "vuh-RAN-duh"
    "wetter": "wˈɛtər",           # plain English comparative, no misaki entry -
                                   # "WET-ter"
    # Rickshaw men / Jinricksha Station post batch (2026-09-09):
    "capped": "kˈapt",            # plain English past tense, no misaki entry -
                                   # same gap as "tapped"/"mapped" above
    "Tomlinson": "tˈɒmlɪnsən",    # "TOM-lin-sun" - Samuel Tomlinson, the
                                   # station's municipal engineer
    "McLeod": "məklˈaʊd",         # "muh-CLOUD" - David McLeod Craik. The
                                   # Scottish name is /məˈklaʊd/, NOT
                                   # "mac-LEE-odd"
    "Craik": "krˈeɪk",            # "krayk" (rhymes with "cake") - David
                                   # McLeod Craik, the municipal architect
    "brickwork": "brˈɪkwɜːk",     # plain English compound, no misaki entry -
                                   # same gap as "phrasebook"/"topline"
    "signage": "sˈaɪnɪdʒ",        # plain English, no misaki entry
    "tableau": "tˈabləʊ",         # "TAB-loh" - as in a street tableau
    "Hokchew": "hˈɒktʃuː",        # "HOK-choo" - Fuzhou dialect group.
                                   # NOT ear-verified yet (samples in
                                   # scratch/the-rickshaw-men-...-pronunciation/)
    "Henghua": "hˈɛŋhwɑː",        # "HENG-hwah" - Xinghua/Putian dialect group.
                                   # NOT ear-verified yet
    "keng": "kˈɛŋ",              # "keng" (rhymes with "ten"+ng) - Hokkien 間,
                                   # in "coolie keng". NOT ear-verified yet
    # Kallang Airport post batch (2026-09-09):
    "Kallang": "kˈɑːlaŋ",         # "KAH-lang", first-syllable stress. Chris
                                   # ear-picked candidate 2 of 3 (2026-09-09).
    "Amelia": "ɐmˈiːliɐ",         # "uh-MEE-lee-uh" - Amelia Earhart. Plain
                                   # name, no misaki entry.
    "Earhart": "ˈɛəhɑːt",         # "AIR-hart" - the aviator. Also covers
                                   # "Earhart's". Chris ear-picked candidate 1
                                   # of 2 (2026-09-09).
    "Wearne's": "wˈɜːnz",         # "WERNZ" - Wearne's Air Service, the first
                                   # local airline. Chris ear-picked candidate 1
                                   # of 2 (2026-09-09).
    "Dorrington": "dˈɒɹɪŋtən",    # "DOR-ing-tun" - Frank Dorrington Ward, the
                                   # PWD architect. Plain name, no misaki entry.
    "hemmed": "hˈɛmd",            # plain English past tense, no misaki entry
    "seawall": "sˈiːwɔːl",        # plain English compound, no misaki entry
    "Lockheed": "lˈɒkhiːd",       # "LOCK-heed" - the aircraft maker
    "façade": "fəsˈɑːd",          # "fuh-SAHD" - the c-cedilla blocks misaki
    "merdeka": "mɜːdˈeɪkə",       # Malay "mer-DAY-ka" (independence). Chris
                                   # ear-picked candidate 1 of 3 (2026-09-09).
    "Paya": "pˈɑːjɑː",            # "PAH-yah" - Paya Lebar. Chris ear-picked
                                   # candidate A of 3 (2026-09-09).
    "Lebar": "lˈɛbɑː",            # "LEH-bar" - Paya Lebar. Chris ear-picked
                                   # candidate A of 3 (2026-09-09).
    # "Assembled in Singapore" car-plants post batch (2026-09-10):
    "Hyundai": "hˈʌndeɪ",         # "HUN-day" (like Sunday). Chris ear-picked
                                   # candidate 1 of 3 (2026-09-10).
    "Hyundai's": "hˈʌndeɪz",      # possessive - flagged separately by the scan
    "Ioniq": "aɪˈɒnɪk",           # "eye-ON-ik" (like "ionic") - Hyundai model.
                                   # Chris ear-picked candidate 1 of 3 (2026-09-10).
    "robotaxi": "rˈəʊbəʊtˌaksi",  # "ROH-boh-tak-see" - robo + taxi compound
    "Enggor": "ˈɛŋɡɔː",           # "ENG-gor" - Enggor Street
    "Émile": "eɪmˈiːl",           # "ay-MEEL" - the accent blocks misaki
    "Brizay": "brɪzˈeɪ",          # "bri-ZAY" - Émile Brizay, the Ford plant architect
    "Percival": "pˈɜːsɪvəl",      # "PUR-si-vuhl" - Lt-Gen Arthur Percival
    "Nissan": "nˈɪsan",           # "NISS-an"
    "industrialisation": "ɪndˌʌstriəlaɪzˈeɪʃən",  # plain English, no misaki entry
    "Mitsubishi": "mˌɪtsʊbˈiːʃi",  # "mit-soo-BEE-shee"
    "Hillview": "hˈɪlvjuː",       # "HILL-vyoo" - Hillview Avenue
    "Mercedes": "məsˈeɪdiːz",     # "mur-SAY-deez"
    "Mercedes-Benz": "məsˌeɪdiːzbˈɛnz",
    "Daihatsu": "daɪhˈatsuː",     # "dye-HAT-soo"
    "Isuzu": "ɪsˈuːzuː",          # "ih-SOO-zoo"
    "Volvo": "vˈɒlvəʊ",           # "VOL-voh"
    "Wearne": "wˈɜːn",            # "WERN" - Wearne Brothers; matches "Wearne's" above
    "Studebaker": "stˈuːdəbeɪkə",  # "STOO-duh-bay-kuh"
    "café": "kˈafeɪ",             # "KAF-ay" - the accent blocks misaki
    # Johor-Singapore Causeway post batch (2026-09-11):
    "Tuas": "twˈɑːs",             # "twahs" (one syllable) - the Singapore
                                   # district / Second Link. Chris ear-picked
                                   # candidate 3 of 3 (2026-09-11).
    "Coode": "kˈuːd",             # "cood" (rhymes with "food") - Coode,
                                   # Fitzmaurice, Wilson & Mitchell, the engineers
    "Fitzmaurice": "fɪtsmˈɒrɪs",  # "fits-MORR-iss"
    "Wilson": "wˈɪlsən",          # plain surname, no misaki entry
    "Topham": "tˈɒpəm",           # "TOP-um" - Topham, Jones & Railton
    "Railton": "rˈeɪltən",        # "RAIL-tun"
    "Argyll": "ɑːɡˈaɪl",          # "ar-GILE" (rhymes with "mile"), stress 2nd -
                                   # the Argyll and Sutherland Highlanders. NOT
                                   # "AR-gill".
    "Gelang": "ɡəlˈaŋ",           # "guh-LANG" - Gelang Patah, Johor (a different
                                   # place from Singapore's Geylang above)
    "Patah": "pˈatɑː",            # "PAH-tah" - Malay "broken"; Gelang Patah

    # Nutmeg / Orchard Road post batch (2026-09-12): straightforward English
    # readings with no realistic alternate pronunciation - added directly
    # without an ear-pick round, unlike the ambiguous batch below. Verified
    # by feeding each string back through misaki.en.G2P() and confirming a
    # clean phoneme string comes back (no "?" marker).
    "Oxley": "ˈɒksli",            # "OX-lee" - Oxley Road / Dr Thomas Oxley
    "Cairnhill": "kˈɛːnhɪl",      # "CAIRN-hill", compositional
    "Bencoolen": "bɛnˈkuːlən",    # "ben-COOL-un" - already a Singapore
                                   # place name (Bencoolen St/MRT)
    "Tanglin": "tˈaŋlɪn",         # "TANG-lin"
    "Lawrence": "ˈlɒrəns",        # plain English name, no misaki entry
    "Niven": "nˈɪvən",            # "NIV-un" - Lawrence Niven, Botanic Gardens
    "Burkill": "bˈɜːkɪl",         # "BUR-kil" - Burkill Hall
    "Edwin": "ˈɛdwɪn",            # plain English name, no misaki entry
    "businessmen": "bˈɪznɪsmɛn",  # misaki has "businessman" but not the
                                   # plural
    "Choo": "ʧˈuː",               # "choo", rhymes with "shoe" - Kwa Geok Choo
    "Balik": "bˈɑːlɪk",           # "BAH-lik" - Malay; Balik Pulau, Penang
    "Kumari": "kuːmˈɑːri",        # "koo-MAH-ree" - artist Kumari Nahappan
    "Nahappan": "nəhˈæpən",       # "nuh-HAP-un"
    "Rajoo": "rəʤˈuː",            # "ruh-JOO" - architect R. T. Rajoo
    "Agri-Horticultural": "ˌaɡɹɪhˌɔːtɪkˈʌlʧəɹəl",  # misaki has
                                   # "agriculture"/"Horticultural" alone but
                                   # not this hyphenated compound as one token

    # The rest of this batch had real alternate readings and were
    # ear-picked by Chris (2026-09-10) from
    # scratch/the-nutmeg-estates-that-became-orchard-road-pronunciation/ -
    # each comment names which candidate of how many he picked.
    "Cuppage": "kˈʌpɪdʒ",         # "CUP-ij" (like cabbage), candidate 1 of 2
    "Killiney": "kˈɪlɪni",        # "KILL-in-ee", candidate 1 of 2
    "Koek": "kˈuːk",              # "kook" (Dutch reading), candidate 1 of 2
    "Seah": "sˈiːə",              # "SEE-ah", candidate 3 of 3
    "Kiat": "kjˈæt",              # "kyat" (one syllable), candidate 2 of 2
    "Peranakan": "pəˈrɑːnəkən",   # "puh-RAH-nuh-kan", candidate 2 of 2
    "Geok": "ɡjˈɒk",              # "gyock" (one syllable), candidate 2 of 2

    # Elizabeth Choy post batch (2026-09-13): single-obvious readings,
    # verified clean by feeding each back through misaki.en.G2P().
    "Choy": "ʧˈY",                # "choy", rhymes with "boy"/"joy" -
                                   # standard Cantonese/Hakka surname reading
    "Choys": "ʧˈYz",
    "testified": "tˈɛstɪfId",     # misaki has "testify"/"testifies" but not
                                   # this past-tense form
    "Mountbatten": "mˈWntbatᵊn",  # "MOUNT-batten"
    "Baden-Powell": "bˈAdᵊnpˌWᵊl",  # "BAY-dn POW-el" (misaki's own partial
                                   # entry reads "Baden" as "BAH-dn", wrong -
                                   # confirmed correct via dictionary source)
    "MacKenzie": "məkˈɛnzi",      # "muh-KEN-zee"
    "Queenstown": "kwˈiːnztWn",   # "QUEENZ-town"; the z was missing, which read as "queentown" (Chris, by ear, 2026-10-20)
    "qipaos": "ʧiːpˈWz",          # "chee-POWZ" - Mandarin "qi" = "chee" sound
    "Su-Moi": "sˈuːmˌY",          # her birth name, Yong Su-Moi - "SOO-moy"
    "Kudat": "kˈuːdat",           # "KOO-dat", her birthplace in Sabah
    "Kadazan": "kɑːdˈɑːzan",      # "kah-DAH-zan", the ethnic group/language
    "Sandakan": "sandˈɑːkan",     # "san-DAH-kan", the Sabah town
    "Selegie": "səlˈɛɡi",         # "suh-LEH-gee" (Selegie Road) - per a
                                   # web search summarising local usage as
                                   # "sə-lə-gi"
    "Margaret's": "mˈɑːɡərəts",   # misaki lacks even plain "Margaret"
    "Khun": "kˈuːn",              # "koon" - Choy Khun Heng, her husband
    "Heng": "hˈɛŋ",                # rhymes with "length" minus the "l"
    "Miyako": "miːjˈɑːkQ",        # "mee-YAH-koh", the Occupation-era
                                   # renaming of the Mental Hospital
    "Jaywick": "ʤˈAwɪk",          # "JAY-wick", Operation Jaywick
    "Gordine": "ɡɔːdˈiːn",        # "gor-DEEN" (like "sardine") - candidate
                                   # 1 of 2, no definitive source found;
                                   # Chris ear-picked from samples in
                                   # scratch/elizabeth-choy-canteen-operator-who-wouldnt-break-pronunciation/

    # Tiong Bahru / SIT post batch (2026-09-12): single-obvious readings.
    "hoc": "hˈɒk",                # "hock" - "ad hoc"
    "Kan": "kˈɑːn",               # "kahn" - architect Robert F. N. Kan
    "prewar": "pɹˈiːwɔː",         # "PREE-wor"
    # "puay kee" fused into one override key (paired with the ABBREVIATION_
    # EXPANSIONS text-rewrite below that joins "puay kee" -> "puay-kee"
    # before phonemization) rather than separate "puay"/"kee" entries -
    # Chris confirmed the "pway" reading for "puay" itself (2026-09-12) but
    # said the two words came out sounding wrong regardless: "puay kee" is
    # one word (airplane) and "chu" is a separate word (house), a 2+1
    # grouping, but as three plain space-separated tokens misaki/Kokoro
    # gave all three equal stress and gaps, so it read as three words
    # instead of two. Fusing the text into a single hyphenated token before
    # phonemization gives it one combined prosodic contour instead.
    "puay-kee": "pwˈAkiː",        # "PWAY-kee", one stress
    "chu": "ʧˈuː",                # "choo" - matches "Choo" already in this
                                   # dict; "puay-kee chu", "aeroplane house"
    # "mei ren" fused the same way as "puay-kee" above (same
    # ABBREVIATION_EXPANSIONS text-rewrite mechanism, below) - Chris
    # (2026-09-12): "Mei-Ren is Beautiful, one word, Wo is a separate
    # word", the same 2+1 grouping problem as puay-kee/chu. He also
    # flagged "wo" itself: its misaki-default reading ("woe", rhyming
    # with "go") "came off as foreign" against the Mandarin word he
    # actually knows - picked candidate 2, "waw" (rhymes with "war", no
    # r), from the 2-candidate ear-pick in
    # scratch/before-hdb-singapore-improvement-trust-tiong-bahru-redo/.
    "mei-ren": "mˈAɹɛn",          # "MAY-ren", one stress
    "wo": "wˈɔː",                 # "waw" - Chris's pick over the
                                   # misaki-default "woe"
    "dockworkers": "dˈɒkwˈɜːkəz",

    "Tiong": "tjˈɒŋ",              # "tyong" (literal spelling, y-glide) -
                                   # candidate 2 of 3, Chris ear-picked
                                   # (2026-09-12) over "chong" (the
                                   # anglicized Hokkien-glide reading, which
                                   # a web summary of local usage had
                                   # suggested) and "tee-ong" (fully spelled)

    "buyback": "bˈIbak",
    "non-resettable": "nˌɒnɹiːsˈɛtəbᵊl",

    # Whampoa post ("Whampoa: The Merchant Who Brought Singapore Its
    # First Ice"): single-obvious readings, plus the post's own subject
    # name "Whampoa" itself.
    "Whampoa": "wˈampQ",           # "WHAM-poh" - stress on first
                                    # syllable, clean "-poh" ending, no
                                    # trailing schwa. Chris ear-picked
                                    # this (2026-09-12) after flagging
                                    # that the first two candidates
                                    # both added an extra "-ah" ("the
                                    # rhyme correctly but... include the
                                    # a in the sound... what is
                                    # typically spoken is WHAMpoh not
                                    # WHAMpoah") - fixed by dropping the
                                    # trailing schwa from "poa" entirely
                                    # rather than just re-picking among
                                    # the original 3 candidates, from
                                    # samples in
                                    # scratch/whampoa-the-merchant-who-brought-singapores-first-ice-pronunciation/.
    "Hoo": "hˈuː",                 # "hoo", rhymes with "who"/"zoo"
    "Huangpu": "hwˈɑːŋpuː",        # "hwahng-poo" - best guess, low
                                    # stakes (single mention, glossing
                                    # the modern place name)
    "shipchandler": "ʃˈɪpʧɑːndlə",  # misaki knows "ship" and "chandler"
                                    # separately but not the closed
                                    # compound as one token
    "Albemarle": "ˈalbəmɑːl",      # "AL-buh-marl", standard English
                                    # place/title name
    "Gilbert": "ɡˈɪlbət",          # "GIL-bət"
    "Frederick": "fɹˈɛdɹɪk",       # "FRED-rick"
    "Bendemeer": "bˈɛndəmˈɪə",     # "BEN-duh-MEER"

    # Bumboats post ("The Bumboats and the River That Was Scrubbed
    # Clean"): single-obvious readings for the boat-trade vocabulary and
    # a few plain-English compound gaps.
    "twakow": "twˈɑːkW",           # "TWAH-kow"
    "twakows": "twˈɑːkWz",
    "tongkang": "tˈɒŋkaŋ",         # "TONG-kang"
    "tongkangs": "tˈɒŋkaŋz",
    "ferried": "fˈɛɹid",           # "FERR-eed", rhymes with "buried"
    "Chulia": "ʧˈuːliə",           # "CHOO-lee-uh"
    "hometown": "hˈQmtWn",         # misaki has "home" and "town"
                                    # separately, not the closed compound
    "towkay": "tˈWkA",             # "TOW-kay"
    "towkays": "tˈWkAz",
    "secondhand": "sˈɛkəndhand",   # misaki has "second" and "hand"
                                    # separately, not the closed compound
    "nightsoil": "nˈItsYl",        # misaki has "night" and "soil"
                                    # separately, not the closed compound
    "Peirce": "pˈɪəs",             # "peers/pierce" - Upper Peirce
                                    # Reservoir
    "Lorong": "lɔːɹˈɒŋ",           # "loh-RONG", Malay "lane" - recurs
                                    # across many Singapore place names
    "Halus": "hˈɑːluːs",           # "HAH-loose" (Lorong Halus)
    "pok": "pˈɒk",                 # "mee pok" - rhymes with "rock", not
                                    # "poke"

    # William Farquhar post ("William Farquhar: The Co-Founder Singapore
    # Wrote Out of Its Own Story"): the subject's own surname recurs
    # constantly, so it got an ear-pick rather than a guess - 3 candidates
    # synthesized to scratch/william-farquhar-the-co-founder-written-out-of-
    # the-story-Farquhar/. Chris picked the traditional Scottish reading
    # ("FAR-kwuh"), confirmed by ear 2026-09-13.
    "Farquhar": "fˈɑːkwə",         # "FAR-kwuh", ear-verified
    "Carimon": "kˈaɹɪmɒn",         # "KAR-i-mon" - the Carimon (Karimun)
                                    # Islands
    "Hussein": "hʊsˈAn",           # "hoo-SAYN"
    "Belawa": "bəlˈɑːwə",          # "buh-LAH-wuh" - Prince Belawa
    "Bugis": "bˈuːɡɪs",            # "BOO-gis", standard Singapore usage
    "Rhio": "ɹˈiːQ",               # "REE-oh" - historical spelling of Riau
    "Crawfurd": "kɹˈɔːfəd",        # "KRAW-fəd", like "Crawford"
    "Demetrius": "dəmˈiːtɹiəs",    # "duh-MEE-tree-us"
    "Boulger": "bˈuːldʒə",         # "BOOL-jer" - best guess, low stakes
                                    # (single mention, Raffles' 1897
                                    # biographer Demetrius Boulger)
    "Bastin": "bˈastɪn",           # "BAS-tin" - historian John Bastin
    "Turnbull": "tˈɜːnbʊl",        # "TURN-bull" - historian Mary Turnbull

    # Marina Barrage post ("Marina Barrage and the End of Singapore's
    # Water-Dependency Anxiety"): single-obvious readings for the water-
    # agreement vocabulary and a couple of plain-English compound gaps.
    "freshwater": "fɹˈɛʃwɔːtə",    # misaki has "fresh" and "water"
                                    # separately, not the closed compound
    "NEWater": "njˈuːwɔːtə",       # "NEW-water" - PUB's reclaimed-water
                                    # brand name, styled as one word
    "Tebrau": "təbɹˈW",            # "tuh-BROW" - the Tebrau River, Johor
    "Scudai": "skuːdˈaɪ",          # "skoo-DYE" - the Scudai River, Johor
    "Tunku": "tˈʊŋkuː",            # "TOONG-koo" - Malay honorific title
    "Rahman": "ɹɑːmˈɑːn",          # "rah-MAHN" - Tunku Abdul Rahman

    # P.S. Hunter post ("Peter Sinclair Hunter: The Health Officer Whose
    # One Report Built Tiong Bahru"): the subject's own middle name, plain
    # English/place-name gaps, and a Latin mosquito-species name.
    "Sinclair": "sˈɪŋkleə",        # "SIN-klair" - the subject's own
                                    # middle name
    "Leonie": "liˈQni",            # "lee-OH-nee" - Leonie Hill Road
    "Swettenham": "swˈɛtənəm",     # "SWET-n-um" - Port Swettenham
    "ludlowi": "lˈʌdlQaɪ",         # "LUD-loh-eye" - Anopheles ludlowi,
                                    # Latin binomial, "-i" genitive read
                                    # as "-eye" per scientific-Latin
                                    # convention
    "Bartley": "bˈɑːtli",          # "BART-lee"
    "Middleton": "mˈɪdltən",       # "MID-l-tun"
    "Wolbachia": "wɒlbˈækiə",      # "wol-BACK-ee-uh" - the bacterium
                                    # genus behind NEA's Project Wolbachia

    # Linggiu Reservoir post: Malay words/names confirmed via Wiktionary
    # IPA (Tinggi, Sungai) or best-effort renderings for names without a
    # confirmed source (Muhyiddin, Yassin, Mentri).
    "Linggiu": "lˈɪŋɡi",           # "LING-ghee" - the post's own repeated
                                    # subject name. Picked by Chris by ear
                                    # from three samples
                                    # (scratch/linggiu-reservoir-
                                    # pronunciation/): candidate 1
                                    # ("LING-ghee-oo", lˈɪŋɡiu) minus its
                                    # trailing "u" sound
    "Tinggi": "tˈiŋɡi",            # Wiktionary IPA /ˈtiŋɡi/ - "Kota Tinggi"
    "Sungai": "sˈuŋaɪ",            # Wiktionary IPA /ˈsuŋaj/ - "river"
    "Muhyiddin": "mˌuːhiːjˈɪdɪn",  # "moo-hee-YID-in" - no confirmed IPA
                                    # source found; best-effort Arabic-
                                    # origin-name rendering
    "Yassin": "jˈɑːsɪn",           # "YAH-sin" - Arabic Yasin/Yaseen name
    "Mentri": "mˈɛntri",           # "MEN-tree" - "Mentri Besar" (Chief
                                    # Minister)
    "homegrown": "ˌhQmɡɹˈQn",      # unknown word (no lexicon entry) -
                                    # built the same way as "outgrown"
                                    # above (home=hQm, grown=ɡɹˈQn)

    # Cold Storage post: the mall "Centrepoint" (compound gap, British
    # spelling), corporate names "Jardine Matheson" and "Macrovalue",
    # and Hokkien/Malay place+brand names "Sheng Siong" and "Joo Chiat".
    "Centrepoint": "sˈɛntəpɔɪnt",  # "SEN-tuh-point" - compound gap, plain
                                    # English ("centre" + "point" both
                                    # phonemize fine alone)
    "Jardine": "dʒˈɑːdɪn",         # "JAR-din" - Jardine Matheson
    "Matheson": "mˈæθɪsən",        # "MATH-ih-sun"
    "Macrovalue": "mˈækroʊvæljuː", # "MAK-roh-val-yoo" - compound gap
    "Siong": "sjˈɒŋ",              # "syong" - Sheng Siong. Built by the
                                    # same "-iong" analogy already
                                    # confirmed by ear for "Tiong" (see
                                    # the SIT/Tiong Bahru post above) -
                                    # not itself ear-verified, but low
                                    # stakes (single mention, well-known
                                    # brand most listeners already know
                                    # how to say)
    "Joo": "dʒˈuː",                # "joo" - Joo Chiat
    "Chiat": "tʃˈiːət",            # "chee-ət" - Joo Chiat, confirmed
                                    # reading (/dʒuː tʃiːət/)
    "mall": "mˈɔːl",               # wrong entry - misaki's own lexicon
                                    # gives ordinary "shopping mall" a
                                    # short-u vowel ("mull"), not the
                                    # standard "mawl" (rhymes with
                                    # "ball"/"hall"). Caught by ear by
                                    # Chris on this post's opening line.
    "malls": "mˈɔːlz",             # plural falls through to "mˈalz"
                                    # ("mals"), not "mall"'s fix above.
                                    # Caught by ear by Chris on the
                                    # Robinsons post (2026-10-24).
    # "reliably" - NOT here. Tried a PRONUNCIATION_OVERRIDES fix
    # ("ɹɪlˈIəbli", reusing "reliable"'s own correct /aɪ/ vowel) but
    # Chris still heard it wrong by ear afterward ("releably" - an "ee"
    # sound where "eye" should be), just less mangled than misaki's own
    # default. This is root cause 5 in docs/pronunciation-fixes.md
    # (correct phonemes, wrong Kokoro acoustic rendering) - a phoneme
    # override doesn't reliably fix this class. Worked around by
    # rewording the Cold Storage post instead ("reliable, controlled
    # cold" in place of "controlled cold, delivered reliably").

    # Tan Kim Seng post - the philanthropist, his English backers, and
    # his descendants.
    "Ge": "ɡˈʌ",                   # "guh" - Chong Wen Ge, a Mandarin
                                    # institution name; single low-stakes
                                    # mention, no sample needed
    "Handyside": "hˈandisaɪd",     # "HAN-dee-side" - the English firm
                                    # that built the fountain, single
                                    # obvious reading
    "Fullerton": "fˈʊlətən",       # "FULL-uh-tun" - Fullerton Square,
                                    # single obvious reading (matches the
                                    # standard British placename stress)
    "Beng": "bˈɛŋ",                # "beng" - Tan Beng Swee. Confirmed by
                                    # Chris by ear (2026-09-16), candidate
                                    # 1 of 2, from samples in scratch/
                                    # tan-kim-seng-and-the-fountain-
                                    # nobody-can-explain-pronunciation/
    "Jiak": "dʒiˈɑk",              # "jee-ahk" - Tan Jiak Kim. Confirmed
                                    # by Chris by ear (2026-09-16),
                                    # candidate 1 of 3, from samples in
                                    # the same folder

    # Cathay Building post - the Loke family, and the building's WWII
    # occupants.
    "Dato": "dˈɑːtoʊ",             # "DAH-toh" - the Malay honorific, single
                                    # obvious reading
    "Tho": "tˈoʊ",                 # "toh" (hard T, not the "th" of
                                    # "though") - Loke Wan Tho, same
                                    # Chinese-surname-romanization pattern
                                    # as "Tock"/"Seng" in the Tan Tock Seng
                                    # post
    "arthouse": "ˈɑːthaʊs",        # plain English compound gap, single
                                    # obvious reading
    "Picturehouse": "pˈɪktʃəhaʊs", # "The Picturehouse" cinema brand,
                                    # single obvious reading
    "Subhas": "səbˈɑːs",           # "suh-BAHSS" - Subhas Chandra Bose.
                                    # Confirmed by Chris by ear
                                    # (2026-09-16), candidate 1 of 2, from
                                    # scratch/the-cathay-building-
                                    # singapores-first-skyscraper-
                                    # pronunciation/ (bose-1/bose-2, each
                                    # covering all three names at once)
    "Chandra": "tʃˈʌndrə",         # "CHUN-druh". Same confirmation as
                                    # "Subhas" above
    "Bose": "bˈoʊs",               # "bohss", rhymes with "dose" - the
                                    # standard English broadcast reading
                                    # (not "bohz"). Same confirmation as
                                    # "Subhas" above
    "Daitoa": "daɪtˈoʊə",          # "dye-TOH-uh" - Japanese 大東亜
                                    # ("Greater East Asia"), romaji
                                    # approximation. Confirmed by Chris by
                                    # ear (2026-09-16), candidate 1 of 2,
                                    # from the same folder
                                    # (japanese-1/japanese-2)
    "Gekijo": "ɡˈɛkidʒˌoʊ",        # "GEH-ki-joh" - Japanese 劇場
                                    # ("theatre"), romaji approximation.
                                    # Same confirmation as "Daitoa" above
    "Syonan": "ʃˈoʊnæn",           # "SHOH-nan" - NOT "sigh-oh-nan": this
                                    # is the Kunrei-shiki romanization of
                                    # Shōnan (昭南), the wartime name for
                                    # occupied Singapore, where "Sy"
                                    # represents the "Sh" sound, not an
                                    # English "s". Confirmed by Chris by
                                    # ear (2026-09-16), candidate 1 of 2,
                                    # from the same folder
                                    # (syonan-1/syonan-2)

    # Botanic Gardens / rubber post - Wickham, Ridley, and Tan Chay Yan.
    "Wickham": "wˈɪkəm",           # "WICK-um" - Henry Wickham, single
                                    # obvious reading (English surname)
    "brasiliensis": "brəzˌɪliˈɛnsɪs",  # "bruh-zil-ee-EN-sis" - Hevea
                                    # brasiliensis, standard botanical
                                    # Latin reading, single mention
    "Kew": "kjˈuː",                # "kyoo" - Kew Gardens, single
                                    # obvious reading
    "Lintang": "lɪntˈɑːŋ",         # "lin-TAHNG" - Bukit Lintang, Malay
                                    # place name, full unstressed vowel
                                    # kept per the standard Malay-name
                                    # approach (cf. Punggol/Tanglin)
    "Asahan": "ˌɑːsəhˈɑːn",        # "ah-suh-HAHN" - Bukit Asahan,
                                    # same Malay-reading approach
    "Chay": "tʃˈeɪ",               # "chay" (rhymes with "day") - Tan
                                    # Chay Yan. Confirmed by Chris by ear
                                    # (2026-09-17), candidate 1 of 3, from
                                    # scratch/the-botanic-gardens-and-the-
                                    # rubber-that-remade-malaya-
                                    # pronunciation/
    "Yan": "jˈɑːn",                # "yahn". Same confirmation as "Chay"
                                    # above
    "Dendrobium": "dɛndrˈoʊbiəm",  # "den-DROH-bee-um" - the orchid
                                    # genus, standard botanical Latin
                                    # reading, single obvious reading
    "Barack": "bərˈɑːk",           # "buh-RAHK" - single obvious reading
    "Michelle": "mɪʃˈɛl",          # "mih-SHEL" - single obvious reading

    # Banana money post - plain English gaps.
    "kg": "kˈɪləɡɹæmz",            # "kilograms" - the unit abbreviation,
                                    # single obvious reading
    "repulped": "ɹiːpˈʌlpt",       # "ree-PULPT" - misaki has "pulp" but
                                    # not this inflected form, single
                                    # obvious reading
    "demonetisation": "dɪmˌɒnɪtaɪzˈeɪʃən",  # "dee-mon-it-eye-ZAY-shun" -
                                    # British spelling (house style),
                                    # single obvious reading

    # John Crawfurd post.
    "Cochinchina": "kˌoʊtʃɪntʃˈaɪnə",  # "koh-chin-CHY-nuh" - the old
                                    # colonial name for southern Vietnam,
                                    # single obvious reading (matches
                                    # "China"'s own vowel)
    "Amherst": "ˈæmərst",          # "AM-erst" - silent h, standard
                                    # English surname/place-name reading,
                                    # single obvious reading
    "ratified": "rˈætɪfaɪd",       # unknown word (no lexicon entry) even
                                    # though "ratify" alone presumably
                                    # works - same narrow inflected-form
                                    # gap as "rallied"/"tapped" above.
                                    # Built by direct analogy with
                                    # "verified"/"clarified"'s working
                                    # "-ified" ending, single obvious
                                    # reading
    "Crawford": "krˈɔːfərd",       # "KRAW-ford" - unknown word (no
                                    # lexicon entry), surprising for such
                                    # a common surname; built from
                                    # "Oxford"'s working "-ford" ending,
                                    # single obvious reading. Distinct
                                    # from "Crawfurd" (the man's actual,
                                    # unflagged spelling) - this entry is
                                    # only for the misspelled street names
    "Temenggong": "təmˈɛŋɡɒŋ",     # "tuh-MENG-gong", penultimate stress
                                    # (standard Malay pattern) - confirmed
                                    # by Chris by ear (2026-09-19),
                                    # candidate 2 of 3, from
                                    # scratch/john-crawfurd-the-diplomat-
                                    # scholar-who-secured-singapores-
                                    # ground-pronunciation/ (no
                                    # authoritative IPA source found;
                                    # Wiktionary/OED both lacking)

    # Fullerton Building post - all single-obvious-reading unless noted.
    "Collyer": "kˈɒljə",           # "COL-yer" (Collyer Quay)
    "Percy": "pˈɜːsi",             # "PUR-see"
    "Dowdeswell": "dˈaʊdzwɛl",     # "DOWDZ-wel" (the architect's surname)
    "BiblioAsia": "bˈɪblioʊˌeɪʒə", # "BIB-lee-oh-AY-zhuh" (NLB's magazine)
    "Hugh": "hjˈuː",               # "hyoo" - misaki has no entry
    "copied": "kˈɒpid",            # "COP-eed" - inflected-form gap, same
                                    # class as "rallied"/"tapped"
    "Mapletree": "mˈeɪpəltɹiː",    # "MAY-pul-tree"
    "Sino": "sˈaɪnoʊ",             # "SY-noh" (Sino Land, the developer)
    "Bedok": "bədˈQk",             # "buh-DOAK" (oh vowel, as in "boat") -
                                    # Chris's re-pick 2026-09-30 on the hills
                                    # post (scratch/hl/samples/bedok/c5),
                                    # replacing "buh-DOK" (bədˈɒk), his first
                                    # pick of 2026-09-20, candidate 1 of 3, from
                                    # scratch/the-fullerton-building-the-
                                    # post-office-with-a-lighthouse-on-
                                    # the-roof-pronunciation/

    # 1915 Singapore Mutiny post - single-obvious-reading unless noted.
    "Alexandra": "ˌalɪɡzˈɑːndɹə",  # "al-ig-ZAHN-druh" (Alexandra Barracks)
    "Elliott": "ˈɛliət",           # "EL-ee-ut"
    "Montcalm": "mɒntkˈɑːm",       # "mont-KAHM" (French cruiser)
    "Otowa": "ˌoʊtˈoʊwɑː",         # "oh-TOH-wah" (Japanese cruiser)
    "court-martialled": "kˈɔːtmˈɑːʃəld",  # "COURT-MAR-shuld"
    "Outram": "ˈuːtɹəm",           # "OOT-rum" (Outram Road)
    "Walton": "wˈɔːltən",          # "WAWL-tun"
    "Ghadar": "ɡədˈɑː",            # "guh-DAH" (Punjabi/Hindi "revolt") -
                                    # confirmed by Chris by ear
                                    # (2026-09-21), candidate 1 of 3, from
                                    # scratch/the-1915-singapore-mutiny-
                                    # the-week-a-regiment-rose-on-chinese-
                                    # new-year-pronunciation/
    "Bidadari": "bɪdɑːdˈɑːri",     # "bi-dah-DAH-ri" (Malay, Bidadari
                                    # Cemetery) - confirmed by Chris by ear
                                    # (2026-09-21), candidate 1 of 3, same
                                    # folder

    # Song Ong Siang post - single-obvious-reading unless noted.
    "Guthrie": "ɡˈʌθɹi",           # "GUTH-ree" (Guthrie Scholarship)
    "Aitken": "ˈeɪtkən",           # "AYT-kin" (James Aitken)
    "Aitken's": "ˈeɪtkənz",        # possessive, needs its own entry
    "Romanised": "ɹˈoʊmənaɪzd",    # "ROH-muh-nized" (British spelling)
    "Bintang": "bɪntˈaŋ",          # "bin-TANG" (Malay "star")
    "Murray": "mˈʌɹi",             # "MUR-ee"
    "Paul": "pˈɔːl",               # "pawl" - misaki has no entry
    "Wheatley": "wˈiːtli",         # "WHEET-lee" (the scholar Paul Wheatley)
    "poorer": "pˈɔːɹə",            # "PAW-ruh" - comparative-form gap
    "Siang": "sjˈɑːŋ",             # "syahng", the Hokkien given name
                                    # (Ong Siang) - confirmed by Chris by
                                    # ear (2026-09-21), candidate 2 of 3,
                                    # from scratch/song-ong-siang-the-
                                    # chronicler-who-became-singapores-
                                    # first-chinese-knight-pronunciation/
    "Kiam": "kjˈɑːm",              # "kyahm" (Song Hoot Kiam, the father) -
                                    # confirmed by Chris by ear
                                    # (2026-09-21), candidate 2 of 2, same
                                    # folder

    # Japanese fishermen post batch (2026-09-21). Japanese / Okinawan names
    # and terms, single-obvious readings (vowels "ɑː"/"iː"/"uː", "Q"=oh, per
    # the existing "Miyako" entry); "Taichong"/"Matos" ear-picked.
    "Prewar": "pɹˈiːwɔː",         # capitalised twin of "prewar" above
    "Hiroshi": "hiːɹˈQʃiː",       # "hee-ROH-shee"
    "Shimizu": "ʃiːmˈiːzuː",      # "shee-MEE-zoo"
    "Takayama": "tɑːkɑːjˈɑːmɑː",  # "tah-kah-YAH-mah"
    "Itarō": "iːtˈɑːɹQ",          # "ee-TAH-roh"
    "Ishizu": "iːʃˈiːzuː",        # "ee-SHEE-zoo"
    "Gyogyō": "ɡjˈQɡjQ",          # "GYOH-gyoh" ("fishery")
    "Kōshi": "kˈQʃiː",            # "KOH-shee" (limited partnership)
    "Kongsi": "kˈɒŋsiː",          # "KONG-see" (Hokkien/Malay "company")
    "Itoman": "iːtˈQmɑːn",        # "ee-TOH-mahn", Okinawa
    "Okinawan": "ˌɒkɪnˈɑːwən",    # "ok-in-AH-wun"
    "muro-ami": "mˌuːɹQˈɑːmiː",   # "moo-roh-AH-mee"
    "Muro-ami": "mˌuːɹQˈɑːmiː",
    "sabani": "sɑːbˈɑːniː",       # "sah-BAH-nee", Okinawan boat
    "Caesio": "sˈiːziQ",          # "SEE-zee-oh", the fusilier genus
    "kelongs": "kəlˈɒŋz",         # "kuh-LONGZ" (Malay kelong, stake trap)
    "katti": "kˈætiː",            # "KAT-ee"
    "katties": "kˈætiːz",
    "Birtwistle": "bˈɜːtwɪsəl",   # "BURT-wiss-ul"
    "Eifuku": "ˈAfuːkuː",         # "AY-foo-koo"
    "Eifuku's": "ˈAfuːkuːz",
    "Rhu": "ɹˈuː",                # "roo" - Tanjong Rhu ("Tanjong" above)
    "karayuki-san": "kˌɑːɹɑːjˈuːkiːsˌɑːn",  # "kah-rah-YOO-kee-sahn"
    "Ōshiro": "ˌQʃˈiːɹQ",         # "oh-SHEE-roh"
    "Gumi": "ɡˈuːmiː",            # "GOO-mee" ("group", firm suffix)
    "Kaneshiro": "kɑːnˈeʃiːɹQ",   # "kah-NEH-shee-roh"
    "Besi": "bˈɛsiː",             # "BEH-see" - Bukit Besi ("Bukit" above)
    "Dungun": "dˈʊŋʊn",           # "DOONG-oon"
    "Kōgyō": "kˈQɡjQ",            # "KOH-gyoh" (Nippon Kōgyō)
    "Rowena": "ɹQˈiːnə",          # "roh-EE-nuh"
    "Kofuku": "kˈQfuːkuː",        # "KOH-foo-koo"
    "Edsall": "ˈɛdsɔːl",          # "ED-sawl" (USS Edsall)
    "Taichong": "tˈIʧɒŋ",         # "TIE-chong" - Chris ear-picked (2026-09-21),
                                   # candidate 1 of 3, from scratch/the-
                                   # japanese-fishermen-pronunciation/
    "Matos": "mˈɑːtɒs",           # "MAH-tos" (de Matos) - Chris ear-picked
                                   # (2026-09-21), candidate 1 of 3, same folder

    # Lim Peng Siang post batch (2026-09-22).
    "heavier": "hˈɛviːə",         # "HEV-ee-uh" - comparative-form gap, same
                                   # failure mode as "poorer" above
    "Puah": "pˈuːɑː",             # "POO-ah" (Lim Ho Puah), single-obvious
                                   # Hokkien-surname reading
    "Oversea": "ˌQvəsˈiː",        # "oh-vuh-SEE" - misaki has plain
                                   # "overseas" but not this variant
                                   # (Oversea-Chinese Bank/OCBC's own name)
    "Mau": "mˈaʊ",                 # "mow" (Lim Peng Mau, the brother) -
                                   # Chris ear-picked (2026-09-22),
                                   # candidate 1 of 3, from scratch/lim-
                                   # peng-siang-pronunciation/
    "Ean": "ˈiːən",                # "EE-un" (Tan Ean Kiam) - Chris
                                   # ear-picked (2026-09-22), candidate 1
                                   # of 3, same folder
    # Opium post batch (2026-09-23).
    "chandu": "ʧˈændu",           # "CHAN-doo" - prepared/boiled smokable
                                   # opium, the Malay/Hokkien loanword used
                                   # throughout the Straits Settlements'
                                   # own ordinances (the "Chandu Revenue
                                   # Ordinance"). Built from "trans"'s "æn"
                                   # (tɹˈænz) plus "Hindu"'s working "-ndu"
                                   # ending (hˈɪndu) - single obvious
                                   # reading, not ear-picked.
    "Riau": "ɹiˈaʊ",              # "ree-OW" - the Riau Islands/Riau
                                   # province, Indonesia, the standard
                                   # English geographic reading. "ri" from
                                   # "read"'s onset (ɹˈid) plus "-au" as
                                   # "Mau"/"Kerbau"'s own "aʊ" diphthong
                                   # above - single obvious reading, not
                                   # ear-picked.
    "Chen": "ʧˈɛn",                # rhymes with "then"/"when"/"hen" (ɛn),
                                   # "ch" onset from "cheer"'s working
                                   # ʧˈɪɹ - the common Mandarin surname
                                   # (Chen Su Lan), single obvious
                                   # anglicized reading.
    "Su": "sˈu",                   # rhymes with "Sue"/"shoe"/"stew" (misaki
                                   # phonemizes "Sue" itself fine, sˈu) -
                                   # half of "Chen Su Lan", single obvious
                                   # anglicized reading.
    "Chandu": "ʧˈændu",           # capitalised variant of "chandu" above
                                   # (the "Chandu Revenue Ordinance") - the
                                   # override dict is case-sensitive, so
                                   # both forms need their own entry.
    "smokable": "smˈOkəbəl",      # unknown word (no lexicon entry), even
                                   # though "smoke" (smˈOk) phonemizes fine
                                   # on its own - same narrow compound/
                                   # inflection gap as "paycheck"/"tapped"
                                   # above. Copied verbatim from misaki's
                                   # own standalone output for this word
                                   # (confirmed working in isolation, just
                                   # not reliably applied in this sentence's
                                   # context).
    "transshipment": "tɹænzʃˈɪpmənt",  # unknown word in this sentence's
                                        # context, even though misaki
                                        # phonemizes it fine standalone -
                                        # copied verbatim from its own
                                        # standalone output.
    "Cheang": "ʧiˈaŋ",             # "chee-ANG" - Cheang Hong Lim, the
                                   # Great Syndicate opium farmer. Chris
                                   # ear-picked (2026-09-23), candidate
                                   # "cheeang2syl" of 4, from
                                   # scratch/opium/cheang/ (over
                                   # chang1syl, cheeyang and
                                   # chung1syl_like_kang, the last of
                                   # which had followed "Kang"'s own
                                   # "-ang"->"-ung" correction above - that
                                   # pattern didn't carry over to this
                                   # name).
    "Hiok": "hiˈɒk",               # "hee-OK" (two syllables) - half of
                                   # "Tan Hiok Nee", one of the Great
                                   # Syndicate's partners. Chris
                                   # ear-picked (2026-09-23), candidate
                                   # "heeok2syl" of 3, from
                                   # scratch/opium/hiok/ (revised from an
                                   # initial "hyok" pick, same day, after
                                   # a second listen).
    # Straits Trading Company post batch (2026-09-24).
    "Brani": "bɹˈɑni",            # "BRAH-nee" - Pulau Brani, the island.
                                   # "-ani" ending from "Rani"'s own
                                   # working phonemes (ɹˈɑni), "br" onset
                                   # from "bring"/"brown" - single obvious
                                   # Malay-place-name reading, not
                                   # ear-picked.
    "Brani's": "bɹˈɑniz",         # possessive of "Brani" above - the
                                   # override dict doesn't derive this
                                   # automatically.
    "Muhlinghaus": "mˈulɪŋhˌaʊs", # "MOO-ling-house" - Herman Muhlinghaus,
                                   # the company's German co-founder. Built
                                   # from "moo" (mˈu) + "ling" (lˈɪŋ) +
                                   # "house" (Mau/Kerbau's own "aʊ"
                                   # diphthong) - not verified by ear yet,
                                   # flag if it sounds off.
    "Gilfillan": "ɡɪlfˈɪlən",     # "gil-FIL-uhn" - the Scottish merchant
                                   # house James Sword came from (Gilfillan,
                                   # Wood & Co). Built from "gill" (ɡˈɪl) +
                                   # "fill" (fˈɪl) + "-an" as an unstressed
                                   # "-ən" (matching "human"'s own "-mən"
                                   # ending) - not verified by ear yet.
    "Wellesley": "wˈɛlzli",       # misaki phonemizes this fine standalone
                                   # but not in this post's actual sentence
                                   # - copied verbatim from its own
                                   # standalone output (Province Wellesley,
                                   # opposite Penang).
    "underway": "ˌʌndəɹwˈA",      # unknown word in this sentence's
                                   # context, even though "under" and "way"
                                   # both phonemize fine standalone -
                                   # built from their working phonemes.
    "Bagnall": "bˈæɡnᵊl",         # "BAG-nuhl" - Sir John Bagnall, the
                                   # company's WWII-era chairman. "bag"
                                   # (bˈæɡ) + the syllabic "-nᵊl" ending
                                   # from "final"'s own working phonemes -
                                   # not verified by ear yet.
    "Berhad": "bəɹhˈæd",          # "buh-RAD" - the Malay/Malaysian
                                   # corporate suffix ("Ltd" equivalent, as
                                   # in Malaysia Smelting Corporation
                                   # Berhad), stress on the second syllable
                                   # matching Malay stress-final place
                                   # names elsewhere in this file (e.g.
                                   # "Kandang") - not verified by ear yet.
    "entrepot": "ˈɑntɹəpO",       # "ON-truh-poh" - the French loanword for
                                   # a trading port, likely to recur across
                                   # this blog's other money-angle posts.
                                   # "O" = the "oh" of "toe"/"logo" already
                                   # used elsewhere in this file - not
                                   # verified by ear yet.
    "Khim": "kˈɪm",                # rhymes with "him"/"Kim" (misaki can't
                                   # phonemize "Kim" either) - half of
                                   # "Chew Gek Khim", the company's current
                                   # Executive Chairman, single obvious
                                   # anglicized reading.
    "Gek": "ɡˈɛk",                 # rhymes with "deck"/"heck" - the other
                                   # half of "Chew Gek Khim", single
                                   # obvious anglicized reading.
    "Tecity": "tˈisɪTi",          # "TEE-sit-ee" - the Tecity Group,
                                   # Straits Trading's current majority
                                   # shareholder. "tea" (tˈi) + "city"'s
                                   # own working phonemes (sˈɪTi), stress
                                   # on the first syllable - single
                                   # obvious reading for a brand name used
                                   # only once, not ear-picked.
    # Spanish dollar post batch (2026-09-24).
    "chopmarks": "ʧˈɑpmˌɑɹks",    # "CHOP-marks" - stamps merchants punched
                                   # into coins. "chop" (ʧˈɑp) + "marks"
                                   # (mˈɑɹks), both working standalone;
                                   # single obvious reading.
    "Bretton": "bɹˈɛtᵊn",          # "BRET-un" - Bretton Woods. "Britain"'s
                                   # working syllabic "-tᵊn" ending with a
                                   # short-e onset; single obvious reading.
    # Newspapers post batch (2026-09-25).
    "Boustead": "bˈuːstɛd",       # "BOO-sted" - Edward Boustead, Free Press
                                   # co-founder. Single obvious English-
                                   # surname reading, not ear-picked.
    "Thaddeus": "θˈædiəs",        # "THAD-ee-us" - Marterus Thaddeus Apcar.
                                   # Single obvious reading.
    "Berita": "bəɹˈitɑ",          # "buh-REE-tah" - Berita Harian (Malay
                                   # "news"). Single obvious Malay reading.
    "Harian": "hɑɹiˈɑn",          # "hah-ree-AHN" - Berita Harian (Malay
                                   # "daily"). Single obvious Malay reading.
    "Murasu": "mˈuɹəsu",          # "MOO-ruh-soo" - Tamil Murasu (Tamil
                                   # "drum"). Single obvious anglicized
                                   # reading of the Tamil word.
    "Mediacorp": "mˈidiəkɔɹp",    # "MEE-dee-uh-corp" - "media" + "corp",
                                   # single obvious reading.
    "Mediacorp's": "mˈidiəkɔɹps", # possessive of the above.
    # Four genuinely ambiguous names, ear-picked by Chris (2026-09-25) from
    # samples in scratch/newspapers/<word>/ - candidate 1 of each.
    "Catchick": "kˈaʧɪk",         # KATCH-ick - Armenian merchant Catchick Moses.
    "Teo": "tˈiO",                 # TEE-oh - Josephine Teo.
    "Apcar": "ˈapkɑɹ",            # AP-kar - Marterus Thaddeus Apcar (Armenian).
    "Marterus": "mɑɹtˈiəɹəs",     # mar-TEER-us.
    # Tanjong Pagar Dock Company post batch (2026-09-25). Single obvious readings:
    "Ord": "ˈɔɹd",                 # Governor Harry St George Ord.
    "Aldwyn": "ˈɔldwɪn",          # "AWLD-win" - Lord St Aldwyn (umpire).
    "Winston": "wˈɪnstən",        # Winston Churchill.
    "Josiah": "ʤOsˈIə",           # "joh-SIGH-uh" - Josiah Wedgwood.
    # Two ambiguous names, ear-picked by Chris (2026-09-25) from samples in
    # scratch/tp/samples/<word>/ - candidate 1 of 3 each.
    "Cloughton": "klˈaʊtən",      # KLOW-ton - Captain William Cloughton.
    "Kheam": "kiˈam",             # kee-AM - Tan Kheam Hock (Hokkien Khiam).
    "Rumney": "rˈʌmni",           # "RUM-nee" - J. Rumney Nicholson. Single obvious reading.
    "Nicholson": "nˈɪkəlsən",     # "NICK-ul-sun". Single obvious reading.
    # David Marshall post batch (2026-09-26). Single obvious readings:
    "Baghdadi": "bɑɡdˈɑdi",       # "bag-DAH-dee" - Baghdadi Jewish.
    "Rendel": "ɹˈɛndᵊl",          # "REN-dl" - Rendel constitution.
    "Lennox-Boyd": "lˈɛnəks bˈɔɪd",  # "LEN-nucks BOYD" - Alan Lennox-Boyd.
    "Malayanisation": "məlˈeɪənaɪzˈeɪʃən",  # "muh-LAY-uh-ny-ZAY-shun".
    "Anson": "ˈænsən",            # "AN-sun" - Anson by-election.
    "Fong": "fˈɒŋ",               # "FONG" - Fong Swee Suan. Single obvious reading.
    # Two ambiguous names, ear-picked by Chris (2026-09-26) from samples in
    # scratch/dm/samples/<word>/ - candidate 1 of 3 each.
    "Suan": "swˈɑn",              # SWAHN - Fong Swee Suan.
    "Chuan": "ʧwˈɑn",             # CHWAHN - Seah Peng Chuan.
    # Sikh police post batch (2026-09-26). Single obvious readings:
    "policemen": "pəlˈismən",     # plural of "policeman" (no lexicon entry).
    "enquiry": "ɪnkwˈIəɹi",       # British "in-KWIRE-ee".
    "Maharaj": "məhˈɑɹɑʤ",        # "muh-HAH-raj" - Bhai Maharaj Singh.
    "Sambu": "sˈɑmbu",            # "SAHM-boo" - Pulau Sambu.
    "Assomull": "ˈɑsOmʌl",        # "AH-soh-mull" - Wassiamull Assomull Mahtani.
    "Mahtani": "mɑtˈɑni",         # "mah-TAH-nee".
    # Two ambiguous names, ear-picked by Chris (2026-09-26) from samples in
    # scratch/sk/samples/<word>/ - candidate 1 of 3 each.
    "Khurruck": "kˈʌɹək",         # KUH-ruck - Khurruck Singh (1850 prisoner).
    "Wassiamull": "wˈɑsiəmʌl",    # WAH-see-uh-mull - Wassiamull Assomull Mahtani.
    # Gurkha Contingent post batch (2026-09-27). Single obvious reading:
    "Duxton": "dˈʌkstən",         # "DUCKS-tun" - Duxton Plain.
    # Two ambiguous names, ear-picked by Chris (2026-09-27) from samples in
    # scratch/gk/samples/<word>/ - candidate 1 of 3 each.
    "Leathart": "lˈiθɑɹt",        # LEE-thart - Major Scott Leathart.
    "Hertogh": "hˈɜːtɒɡ",         # HER-tog - Maria Hertogh (usual Singapore reading).
    # 1948 election post batch (2026-09-27). Single obvious readings:
    "Laycock": "lˈAkɒk",          # "LAY-cock" - John Laycock.
    "Sardon": "sˈɑɹdɒn",          # "SAR-don" - Sardon bin Haji Zubir.
    "Goho": "ɡˈOhO",              # "GOH-hoh" - S. C. Goho.
    # Three ambiguous names, ear-picked by Chris (2026-09-27) from samples in
    # scratch/el/samples/<word>/ - candidate 1 of 3 each.
    "Thio": "tˈiO",               # TEE-oh - Thio Chan Bee.
    "Mallal": "məlˈɑl",           # muh-LAHL - N. A. Mallal.
    "Namazie": "nəmˈɑzi",         # nuh-MAH-zee - M. J. Namazie.
    # Bhai Maharaj Singh post batch (2026-09-27). Standard / origin-language readings:
    "Dalhousie": "dælhˈaʊzi",     # "dal-HOW-zee" - Lord Dalhousie (standard).
    "Ranjit": "ɹˈʌnʤɪt",          # "RUN-jit" - Maharaja Ranjit Singh (Punjabi ਰਣਜੀਤ).
    "Adampur": "ˈɑdəmpʊɹ",        # "AH-dum-poor" - town in Jalandhar district.
    "Mahomed": "məhˈɒməd",        # "muh-HOM-ud" - the ship Mahomed Shaw (period spelling).
    "Gooroo": "ɡˈuɹu",            # "GOO-roo" - the paper's 1850s spelling of "guru".
    "keramat": "kəɹˈɑmæt",        # "kuh-RAH-mat" - Malay keramat, a holy grave.
    "Naurangabad": "naʊɹˌʌŋɡəbˈɑd",  # "now-RUNG-uh-BAHD" - Naurangabad, Punjab.
    "Karam": "kˈʌɹəm",            # "KUH-rum" - "Baba Karam Singh" (Punjabi ਕਰਮ).
    # Early banks post batch (2026-09-28). Standard / origin-language readings:
    "Hongkong": "hˌɒŋkˈɒŋ",       # old one-word spelling of Hong Kong.
    "Chettiars": "ʧˈɛtiəɹz",      # "CHET-ee-ars" - Tamil Chettiar moneylenders.
    "Chettiars'": "ʧˈɛtiəɹz",     # possessive, same sound.
    # Chris left these to Claude (2026-09-28); candidate 1 chosen, closest to the
    # Dutch and Tamil originals (samples in scratch/bk/samples/):
    "Nederlandsche": "nˈAdəɹlˌɑntsə",  # Dutch "NAY-der-lahnt-suh".
    "Handel-Maatschappij": "hˈɑndᵊl mˈɑtskəpˌI",  # Dutch "HAHN-dl MAHT-skuh-pie".
    "Thendayuthapani": "tˌɛndəjˈuθəpˌɑni",  # Tamil "then-duh-YOO-thuh-pah-nee".
    # misaki's British lexicon reduces the middle vowel ("MUN-ih-lenders", heard
    # as "monalenders"); Chris picked the two-stress "money lenders" reading
    # (2026-09-28, samples in scratch/bk/samples/moneylenders/).
    "moneylenders": "mˈʌni lˈɛndəz",
    # Indian convicts post batch (2026-09-28). Standard English readings:
    "Horatio": "həɹˈAʃiQ",        # the brig Horatio - "huh-RAY-shee-oh".
    "Coleman": "kˈQlmən",         # G. D. Coleman, the architect.
    "Ronald": "ɹˈɒnəld",
    "MacPherson": "məkfˈɜːsən",   # Ronald MacPherson, St Andrew's designer.
    "incurred": "ɪnkˈɜːd",        # plain English, missing from the lexicon.
    "artizans": "ˌɑːtɪzˈanz",     # old spelling of "artisans" in a McNair quote.
    "Andaman": "ˈandəmən",        # "AN-duh-mun" (Andaman Islands).
    "Uttar": "ˈʊtə",              # Uttar Pradesh - "OO-tuh pruh-DESH".
    "Pradesh": "pɹədˈɛʃ",
    "dhobies": "dˈQbiz",          # matches misaki's own "dhobis" / our "Dhoby".
    "chunam": "ʧuːnˈam",          # Anglo-Indian lime plaster, "choo-NAM".
    "Madrasis": "mədɹˈasiz",      # people from Madras, matching "Madras" (mədɹˈas).
    "Bras": "bɹˈɑːs",             # Bras Basah - "brass", not the plural of "bra".
    # Foreign names, Claude's picks from the origin languages (Chris left
    # hard foreign names to Claude, 2026-09-28):
    "Paknam": "pˌɑːknˈɑːm",       # Thai Pak Nam, "pahk-NAHM".
    "Hammapah": "hˈaməpɑː",       # South Indian -appa name, first-syllable stress.
    "Bawajee": "bˈɑːwɑːʤiː",      # Marathi Bawaji, "BAH-wah-jee".
    "Rajaram": "ɹˈɑːʤɑːɹˌɑːm",    # Marathi Rajaram, "RAH-jah-rahm".
    # Chris's ear-picks (2026-09-28, samples in scratch/ic/samples/):
    "Basah": "bˈɑːsɑː",           # Bras Basah - "brass BAH-sah".
    "Somapah": "sˈQməpɑː",        # Somapah (Village/Road) - "SOH-muh-pah".
    # Shoreline/reclamation post batch (2026-09-29). Standard / origin-language readings:
    "Mazu": "mˈɑːʣuː",            # Mandarin Mazu, sea goddess - "MAH-dzoo".
    "Wallich": "wˈɒlɪk",          # Mount Wallich, after the botanist Nathaniel Wallich.
    "MacRitchie": "mˌak ɹˈɪʧi",   # James MacRitchie - "mak RIT-chee", break after "Mac" (Chris's pick 2026-09-29; the fused reading slid into "muh-KRITCH-ee").
    "Finlayson": "fˈɪnləsən",     # Finlayson Green.
    "Al-Abrar": "ˌalabɹˈɑː",      # Al-Abrar Mosque, Arabic al-Abrar.
    "Nagore": "nˈɑːɡɔː",          # Nagore Dargah, Tamil Nadu town - "NAH-gor".
    "Dargah": "dˈɑːɡɑː",          # lexicon gives "DOOR-gah"; Persian dargah is "DAR-gah".
    # misaki's British lexicon has the short "a" of "lab" ("LAB-er-ers");
    # Singapore/British usage is "LAY-buh-ruhz", like "labour" (lˈAbə).
    # Chris caught it on the shoreline post (2026-09-29).
    "labourers": "lˈAbəɹəz",
    "labourer": "lˈAbəɹə",
    # Vanished-hills post batch (2026-09-30). Standard readings:
    "Erskine": "ˈɜːskɪn",         # Mount Erskine / Erskine Road - "ER-skin".
    "Faber": "fˈAbə",             # Mount Faber - "FAY-buh".
    "Nathaniel": "nəθˈanjəl",
    "Mohammed": "məhˈamɪd",       # matches misaki's own "Muhammad".
    "Habib": "hˈɑːbɪb",           # Arabic Habib - "HAH-bib".
    "al-Habshi": "ˌalhˈabʃi",     # Arabic al-Habshi.
    # Chris's ear-picks, 2026-09-30 (samples in scratch/hl/samples/):
    "Fook": "fˈʊk",               # Fook Tet Soo Khek temple - "FOOK-tet-SOO-kek".
    "Tet": "tˈɛt",
    "Soo": "sˈuː",
    "Khek": "kˈɛk",
    "Keramat": "kəɹˈɑːmat",       # Malay keramat - "keh-RAH-mat".
    "Salleh": "sˈalɛ",            # Malay Salleh - "SAL-leh".
    # Chinese banks post batch (2026-09-30). Standard readings:
    "overdrawn": "ˌOvədɹˈɔːn",    # plain English, missing from the lexicon.
    "Wong": "wˈɒŋ",               # Wong Ah Fook (Cantonese Wong) - "WONG".
    # Chris's ear-picks, 2026-09-30 (samples in scratch/cb/samples/):
    "Yik": "jˈɪk",                # Kwong Yik - "KWONG-yik".
    "Sze": "sˈiː",                # Sze Hai Tong - "SEE-high-tong".
    "Oei": "wˈiː",                # Oei Tiong Ham - "WEE".
    "Eu": "jˈuː",                 # Eu Tong Sen - "YOO".
    # Three-part Chinese names read as three separate stressed words sound
    # fragmented; fused (via the ABBREVIATION_EXPANSIONS rewrite) with the same
    # light stress on every syllable. Chris's pick c5, 2026-09-30
    # (scratch/cb/samples/lim-boon-keng/).
    "Lim-Boon-Keng": "lˌɪm bˌuːn kˌAŋ",
    # Same treatment for the other names in the Chinese banks post (Chris
    # approved the fused_even sample, 2026-09-30, scratch/cb/samples/other-names/):
    "Oei-Tiong-Ham": "wˌiː tjˌɒŋ hˌam",
    "Eu-Tong-Sen": "jˌuː tˌɒŋ sˌɛn",
    "Lee-Kong-Chian": "lˌiː kˌɒŋ kjˌɛn",
    "Lim-Nee-Soon": "lˌɪm nˌiː sˌuːn",
    "Tan-Ean-Kiam": "tˌan ˌiːən kjˌɑːm",
    # Lim Kim San post re-voice (2026-10-20): fused three-part names, even stress.
    "Lim-Kim-San": "lˌɪm kˌɪm sˌɑːn",
    "Goh-Keng-Swee": "ɡˈQ kˌAŋ swˌiː",  # main stress on Goh so it falls, not rises (Chris, by ear, 2026-10-20).
    "Lim-Choon-Huat": "lˌɪm ʧˌuːn hwˌɑːt",   # his father; Hokkien "hwaht".
    "Tan-Siew-Sin": "tˌan sjˌuː sˌɪn",
    "Pang-Gek-Kim": "pˌɑŋ ɡˌɛk kˌɪm",
    "Lee-Kuan-Yew": "lˌiː kwˌɑːn jˌuː",
    "Ramon": "ɹɑːmˈOn",                  # "rah-MOHN" - Ramon Magsaysay.
    "Magsaysay": "mɑːɡsˈIsI",             # "mahg-SIGH-sigh".
    # Borneo-to-Singapore post (2026-10-21).
    "Brooke": "bɹˈʊk",                    # Rajah James Brooke.
    "Kapitan": "kˌɑːpiːtˈɑːn",            # Malay "kah-pee-TAHN", as in Kapitan Cina.
    "Cina": "ʧˈiːnɑː",                    # Malay "CHEE-nah".
    "Bonnie": "bˈɒni",
    "MacEwen": "məkjˈuːən",
    "Bau": "bˈW",                         # the Sarawak gold town, "bow" as in "cow".
    "Ransome": "ɹˈansəm",
    "Zehnder": "zˈɛndəɹ",                 # "ZEN-der", as Zehnder Road is said locally.
    "Cathay-Keris": "kaθˈA kəɹˈiːs",      # the Singapore film studio; Malay keris "kuh-REES".
    "Ramlah": "ɹˈamlɑː",
    "Siput": "sˈiːpʊt",                   # Malay "SEE-put", "snail".
    "bangsawan": "bɑŋsˈɑːwɑn",            # Malay opera.
    "Dollah": "dˈɒlɑː",
    "Waktu": "wˈɑktuː",
    "di": "dˌiː",                         # Malay "at", as in Singapura di Waktu Malam.
    "Merdeka": "məɹdˈAkɑː",
    "Murni": "mˈʊɹni",
    "Anita": "ənˈiːtə",
    "Pusara": "puːsˈɑːɹɑː",
    "Abadi": "ɑːbˈɑːdi",
    "Cobbold": "kˈɒbOld",
    "Sabahan": "sɑːbˈɑːən",
    "Sabahans": "sɑːbˈɑːənz",
    "Sarawakian": "sˌɑːɹɑːwˈɑːkiən",
    "Sarawakians": "sˌɑːɹɑːwˈɑːkiənz",
    "Sarikei": "sˈɑːɹikA",
    "Kinabalu": "kˌɪnəbəlˈuː",            # "kin-uh-buh-LOO".
    "Robbi": "ɹˈɒbi",
    "Sapinggi": "sɑːpˈɪŋɡi",
    "Masirin": "mɑːsˈiːɹɪn",
    "Solungin": "sOlˈʊŋɪn",
    "Heeren": "hˈɪəɹən",                  # Dutch "heeren", "gentlemen".
    # Labuan post.
    "labuhan": "lɑːbˈuːhɑːn",             # Malay "harbour", "lah-BOO-hahn".
    "Saifuddin": "sIfˈʊdɪn",              # Sultan Omar Ali Saifuddin II of Brunei.
    "Rodney": "ɹˈɒdni",
    "Mundy": "mˈʌndi",
    "Catherine": "kˈaθəɹɪn",
    "Tanjung": "tˈandʒʊŋ",                # Malay "cape", same word as "Tanjong" above.
    "Kubong": "kˈuːbɒŋ",                  # Tanjung Kubong.
    "Laurence": "lˈɒɹəns",
    "Guillemard": "ɡˈɪləmɑːd",            # Sir Laurence Guillemard, of Guillemard Road.
    "Maundrell": "mˈɔːndɹəl",
    "Jesselton": "dʒˈɛsəltən",            # today's Kota Kinabalu.
    "Toshinari": "tˌOʃɪnˈɑːɹi",
    "Maeda": "mɑːˈeɪdə",                  # "mah-AY-duh".
    "Maeda's": "mɑːˈeɪdəz",
    "Bintulu": "bɪntˈuːluː",
    "Masao": "mɑːsˈɑːO",
    "Wootten": "wˈʊtən",
    "Layang-Layangan": "lɑːjˈɑːŋ lɑːjˈɑːŋən",  # Malay, "lah-YAHNG lah-YAHNG-an".
    # Saving for the Emperor post (2026-10-22). Single obvious readings:
    "Seiji": "sˈeɪdʒi",                  # "SAY-jee" - Seiji Hamada, Postal Administrator.
    "Hamada": "hɑːmˈɑːdə",               # "hah-MAH-duh".
    "Tencho": "tˈɛntʃoʊ",                # "TEN-choh" - Tencho Setsu, the Emperor's birthday.
    "Setsu": "sˈɛtsuː",                  # "SET-soo".
    "Kyoei": "kjˈoʊeɪ",                  # "KYOH-ay" - the Kyoei Gekijo cinema.
    # Southern Special Students post (2026-10-23). Single obvious readings:
    "Woodsville": "wˈʊdzvɪl",            # "WOODZ-vil", off Upper Serangoon Road.
    "Bostam": "bˈɒstɑːm",                # "BOS-tahm".
    "Kasmani": "kɑːsmˈɑːni",             # "kahs-MAH-nee".
    "Nanpō": "nˈɑːnpoʊ",                 # as "Nanpo".
    "tokubetsu": "tˌoʊkuːbˈɛtsuː",       # "toh-koo-BET-soo".
    "ryūgakusei": "ɹjˌuːɡɑːkuːsˈeɪ",     # "ryoo-gah-koo-SAY".
    "Ryugakusei": "ɹjˌuːɡɑːkuːsˈeɪ",
    "Gunseikan": "ɡˌʊnseɪkˈɑːn",         # "goon-say-KAHN".
    "Aoki": "ɑːˈoʊki",                   # "ah-OH-kee" - Kazuo Aoki.
    "Kunrenjo": "kˌʊnɹɛnʤˈoʊ",           # "koon-ren-JOH".
    "Kunrensho": "kˌʊnɹɛnʃˈoʊ",          # "koon-ren-SHOH".
    "Kyoji": "kjˈoʊʤi",                  # "KYOH-jee".
    "Sunagawa": "sˌuːnɑːɡˈɑːwə",         # "soo-nah-GAH-wah".
    "Mitsuo": "mˈiːtsuːoʊ",              # "MEET-soo-oh".
    "Matsunaga": "mˌɑːtsuːnˈɑːɡə",       # "maht-soo-NAH-gah".
    "kokuminfuku": "kˌoʊkuːmɪnfˈuːkuː",  # "koh-koo-min-FOO-koo".
    "Kokusai": "kˈoʊkuːsaɪ",             # "KOH-koo-sigh".
    "Gakuyukai": "ɡˌɑːkuːjuːkˈaɪ",       # "gah-koo-yoo-KYE".
    "Ungku": "ˈʊŋkuː",                   # Malay, "OONG-koo".
    "Aziz": "ɑːzˈiːz",                   # "ah-ZEEZ".
    "Mohsen": "mˈoʊsɪn",                 # "MOH-sin" - both spellings, as the paper gave them.
    "Mohsin": "mˈoʊsɪn",
    "Waseda": "wɑːsˈeɪdə",               # "wah-SAY-dah".
    "Mahat": "mɑːhˈɑːt",                 # "mah-HAHT".
    "Hassan": "hˈæsən",                  # "HAS-un".
    "Ahmat": "ˈɑːmɑːt",                  # "AH-maht".
    "Yusoffe": "jˈuːsɒf",                # as "Yusof".
    "Yusuf": "jˈuːsʊf",                  # "YOO-soof".
    "Nik": "nˈɪk",
    "Itsukaichi": "ˌiːtsuːkˈaɪtʃi",      # "eet-soo-KYE-chee".
    "Kozenji": "koʊzˈɛnʤi",              # "koh-ZEN-jee".
    "Saeki": "sɑːˈeɪki",                 # "sah-AY-kee".
    "Meiko": "mˈeɪkoʊ",                  # "MAY-koh".
    "Kurihara": "kˌʊɹihˈɑːɹə",           # "koo-ree-HAH-rah".
    "Hamajima": "hˌɑːmɑːʤˈiːmə",         # "hah-mah-JEE-mah".
    "Yoshihiro": "jˌoʊʃihˈiːɹoʊ",        # "yoh-shee-HEE-roh".
    "Yura": "jˈuːɹə",                    # "YOO-rah" - Yura Halim, a pen name.
    "Halim": "hɑːlˈiːm",                 # "hah-LEEM".
    "Peliharakan": "pəlˌiːhɑːɹˈɑːkən",   # Malay, "puh-lee-hah-RAH-kun".
    "menteri": "məntˈɛɹi",               # Malay, "mun-TEH-ree".
    "besar": "bəsˈɑːɹ",                  # Malay, "buh-SAR".
    "Universiti": "jˌuːnɪvˈɜːsɪti",      # read as "University".
    "Teknologi": "tɛknˈɒləʤi",           # read as "Technology".
    "Debu": "dəbˈuː",                    # Malay, "duh-BOO" - Debu Hiroshima.
    "Kenkichi": "kˈɛŋkitʃi",             # "KENG-kee-chee".
    "Sonobe": "sˌoʊnoʊbˈeɪ",             # "soh-noh-BAY".
    "Toshie": "tˈoʊʃiɛ",                 # "TOH-shee-eh".
    "Hiroso": "hiɹˈoʊsoʊ",               # "hee-ROH-soh".
    "Niimi": "nˈiːmi",                   # "NEE-mee".
    "Monbukagakusho": "mˌoʊnbuːkɑːɡɑːkˈuːʃoʊ",  # "mohn-boo-kah-gah-KOO-shoh".
    "Alsagoff": "ˈælsəɡɒf",              # "AL-suh-gof"; Chris picked A by ear (2026-10-23).
    "Pengiran": "pˈɛŋiɹɑːn",             # Brunei title, "PENG-ee-ran"; Chris picked A by ear (2026-10-23).
    "TOPACS": "tˈoʊpʌks",                # the Tokyo firm Chris trained at, "TOH-puks"; Chris picked I by ear (2026-10-23).
    # Marquis Tokugawa post (2026-10-23):
    "Yoshichika": "jˌoʊʃitʃˈiːkə",       # "yoh-shee-CHEE-kah".
    "Holttum": "hˈɒltəm",                # "HOL-tum".
    "Holttum's": "hˈɒltəmz",
    "Tanakadate": "tˌɑːnɑːkɑːdˈɑːteɪ",   # "tah-nah-kah-DAH-teh".
    "Tanakadate's": "tˌɑːnɑːkɑːdˈɑːteɪz",
    "Hidezō": "hˌiːdɛzˈoʊ",             # "hee-deh-ZOH".
    "Hideso": "hˌiːdɛsˈoʊ",              # the 1942 paper's spelling, read as written.
    "kazoku": "kɑːzˈoʊkuː",              # "kah-ZOH-koo".
    "kōshaku": "kˈoʊʃɑːkuː",            # "KOH-shah-koo" (both ranks).
    "hakushaku": "hˌɑːkuːʃˈɑːkuː",       # "hah-koo-SHAH-koo".
    "shishaku": "ʃˈiːʃɑːkuː",            # "SHEE-shah-koo".
    "danshaku": "dˈɑːnʃɑːkuː",           # "DAHN-shah-koo".
    "Matsudaira": "mˌɑːtsuːdˈaɪɹə",      # "maht-soo-DYE-rah".
    "Shungaku": "ʃˈʊŋɡɑːkuː",            # "SHOONG-gah-koo".
    "Owari": "oʊwˈɑːɹi",                 # "oh-WAH-ree".
    "Muar": "mˈuːɑː",                    # Johor town, "MOO-ah".
    "toragari": "tˌoʊɹɑːɡˈɑːɹi",         # "toh-rah-GAH-ree".
    "tonosama": "tˌoʊnoʊsˈɑːmə",         # "toh-noh-SAH-mah".
    "Kwan": "kwˈɑːn",                    # 寛, read as written, "KWAHN"; Chris picked B by ear (2026-10-23).
    "Koriba": "kˈoʊɹibə",                # 郡場, "KOH-ree-bah"; Chris picked A by ear (2026-10-23).
    # Chek Jawa post (2026-10-23):
    "Chek": "ʧˈɛk",                      # "check".
    "Jawa": "ʤˈɑːwə",                    # Malay, "JAH-wuh"; Chris picked A by ear (2026-10-23).
    "Jawa's": "ʤˈɑːwəz",
    "Sekudu": "səkˈuːduː",               # Pulau Sekudu, "suh-KOO-doo".
    "Langdon": "lˈæŋdən",
    "Lin": "lˈɪn",
    "filmmaker": "fˈɪlmmeɪkə",
    "Tan-Koh-Siang": "tˌan kˌoʊ sjˌɑːŋ",
    "Lee-Thor-Seng": "lˌiː tˌɔː sˌɛŋ",
    # Singapore Sweep post (2026-10-23):
    "Toto": "tˈoʊtoʊ",                   # "TOH-toh".
    "Farrer": "fˈɛɹəɹ",                  # Farrer Park, "FAIR-er" (ear-pick B).
    "Kreta": "kɹˈeɪtə",                  # Kreta Ayer, Malay "KRAY-tuh".
    "Totalisator": "tˈoʊtəlaɪzˌeɪtəɹ",   # "TOH-tuh-lie-zay-ter".
    "chap-ji-kee": "ʧˌʌp ʤˌiː kˌiː",     # Hokkien 十二支 "twelve cards", even stress.
    "Choo-Poh-Keng": "ʧˌuː pˌoʊ kˌAŋ",   # fused, even stress; "Keng" as above.
    "Tang-See-Chim": "tˌɑŋ sˌiː ʧˌɪm",   # fused, even stress.
    # Turf Club post (2026-10-24):
    "Macleod": "məklˈaʊd",               # W. H. M. Read, "muh-KLOWD" (ear-pick A).
    "Indranee": "ɪndɹˈɑːni",             # Indranee Rajah, "in-DRAH-nee" (ear-pick A).
    # Robinsons post (2026-10-24), all ear-pick A:
    "Gaborian": "ɡəbˈɔːɹiən",            # James Gaborian Spicer, "guh-BOR-ee-un".
    "Rappa": "ɹˈapə",                    # George Rappa Junior, "RAP-uh".
    "Al-Futtaim": "alfʊtˈIm",            # Al-Futtaim Group, "al-fuh-TIME".
    "Canningvale": "kˈanɪŋvAl",          # Australian firm, "CAN-ing-vale".
    # Selarang Square post (2026-10-24):
    "Selarang": "səlˈɑːɹaŋ",             # Malay, "suh-LAH-rang" (default said "SEL-uh-rang").
    "Beting": "bətˈɪŋ",                  # Malay "sandbank", "buh-TING" (default "betting").
    "Kusah": "kˈuːsa",                   # Beting Kusah, "KOO-sah".
    "Galleghan": "ɡˈaləɡən",             # Lt-Col Frederick Galleghan, "GAL-uh-gun".
    "ANZUK": "ˈanzʊk",                   # the 1971-74 force, "AN-zuk", not spelled out.
    "Fukuye": "fʊkˈuːA",                 # Gen. Fukuye Shimpei, "foo-KOO-ay" (ear-pick A).
    "Breavington": "bɹˈiːvɪŋtən",        # Cpl Rodney Breavington, "BREE-ving-tun" (ear-pick A).
    # Hajjah Fatimah post (2026-10-24):
    "Hajjah": "hˈaʤə",                   # the title of a woman who has made the hajj, "HAH-juh".
    "binte": "bˈɪntə",                   # Malay "daughter of", "BIN-tuh".
    "Begbie": "bˈɛɡbi",                  # Capt. Peter Begbie, "BEG-bee".
    "Penyengat": "pənjˈɛŋat",            # Pulau Penyengat, Riau, "puh-NYENG-at".
    "Gowa": "ɡˈOwə",                     # the Bugis kingdom in Sulawesi, "GOH-wuh".
    "Siti": "sˈiti",                     # Raja Siti, "SEE-tee".
    "Ahmed": "ˈɑːmɛd",                   # Syed Ahmed Alsagoff, "AH-med".
    "Hadhrami": "hadɹˈɑːmi",             # from Hadhramaut, "had-RAH-mee".
    "craftsmen": "kɹˈɑːftsmən",          # plural missed by misaki.
    "Khadijah": "kadˈiːʤa",              # Masjid Khadijah, "ka-DEE-jah".
    "Mak": "mˈak",                       # Mak Minah Palembang, Malay "mother", "MAK".
    "Darul": "dˈɑːɹʊl",                  # Masjid Darul Aman, "DAH-rul".
    "Aman": "ɐmˈɑːn",                    # Darul Aman, "uh-MAHN".
    "et": "ˈA",                          # French "and", as in Brossard et Mopin, "ay".
    "Mopin": "mˈɒpɪn",                   # Brossard et Mopin, "MOP-in".
    "MUIS": "mˈuːɪs",                    # Majlis Ugama Islam Singapura, "MOO-iss" (ear-pick B).
    "Fatimah": "fˈɑːtima",               # Hajjah Fatimah, "FAH-ti-mah" (ear-pick C).
    "Fatimah's": "fˈɑːtimaz",            # possessive of the above.
    "Brossard": "bɹˈɒsɑːd",              # Brossard et Mopin, "BROSS-ard" (ear-pick A).
    # Cemeteries post (2026-10-24):
    "columbaria": "kˌɒləmbˈɛəɹiə",       # plural of columbarium, "col-um-BAIR-ee-uh".
    "Lornie": "lˈɔːni",                  # Lornie Road, "LOR-nee".
    "Theng": "tˈɛŋ",                     # Peck San Theng, "TENG".
    "Bishan": "bˈiʃan",                  # the town, Mandarin Bishan, "BEE-shan".
    "reburied": "ɹiːbˈɛɹid",             # "ree-BERR-eed".
    "Mandai": "mˈandI",                  # Mandai Road, "MUN-dye".
    "Theresa's": "təɹˈiːzəz",            # St Theresa's Church, "tuh-REE-zuhz".
    # Chinese Protectorate post (2026-10-24):
    "Kuk": "kˈʊk", "Leung": "lˈiːʊŋ", "Siok": "sˈiɒk",                       # Poh Leung Kuk, Cantonese "guk", "KOOK".
    "sinkeh": "sˈɪnkA",                  # Hokkien "new guest", a new arrival, "SIN-kay".
    "Larut": "lˈaɹʊt",                   # the Larut wars in Perak, "LAH-root".
    "mui": "mˈuːi",                      # mui tsai, Cantonese, "MOO-ee".
    "tsai": "ʦˈI",                       # mui tsai, "TSYE".
    "Remo": "ɹˈɛmO",                     # San Remo, "REH-moh".
    "Powell": "pˈaʊəl",                  # Francis Powell, "POW-ul".
    "Crofton": "kɹˈɒftən",               # George Crofton Wray, "CROF-tun".
    "Wray": "ɹˈA",                       # "RAY".
    "Evans": "ˈɛvənz",                   # William Evans, "EV-unz".
    "taskforce": "tˈɑːskfɔːs",           # "TASK-force".
    # Kusu Island post (2026-10-25):
    "Kusu": "kˈuːsuː",                    # Hokkien "KOO-soo", tortoise.
    "Koosoo": "kˈuːsuː",                  # the same name in an 1875 spelling.
    "Datok": "dˈɑːtɒk",                   # Malay "DAH-tok".
    "Kramat": "kəɹˈɑːmat",                # as "Keramat".
    "Tembakul": "tɛmbˈɑːkʊl",             # Malay "tem-BAH-kool", the mudskipper.
    "Nenek": "nˈenɛk",                    # Malay "NEH-nek", grandmother.
    "Ghalib": "ɡˈɑːlɪb",                  # "GHAH-lib".
    "Sharifah": "ʃaɹˈiːfa",               # "sha-REE-fah".
    "Chik": "ʧˈɪk",
    "Embee": "ˈɛmbiː",
    "Samsudin": "sˈamsʊdɪn",              # "SAHM-soo-din".
    "Gibson": "ɡˈɪbsən",
    "Nanyin": "nˈɑːnjɪn",                 # "NAHN-yin", Southern Chinese music.
    "Leng": "lˈɛŋ",                       # Siong Leng.
    "Seet-Seng-Huat": "sˌiːt sˌɛŋ hwˌɑːt",  # fused, even stress.
    "Hoo-Tiang-Lai": "hˌuː tjˌaŋ lˌaɪ",     # fused, even stress.
    # Changi Murals post (2026-10-25):
    "billiard": "bˈɪliəd",
    "Luke": "lˈuːk",
    "Luke's": "lˈuːks",
    "Batok": "bˈɑːtɒk",                   # Bukit Batok, Malay "BAH-tok".
    "Payne": "pˈeɪn",
    "airmen": "ˈɛːmən",
    "Searle": "sˈɜːl",                    # Ronald Searle, "SURL".
    "Hammond": "hˈamənd",
    "Bridport": "bɹˈɪdpɔːt",
    "Healey": "hˈiːli",
    "Larkhill": "lˈɑːkhɪl",
    "PoW": "pˌiː ˌəʊ dˈʌbəljuː",          # "P-O-W" in a 1959 headline.
    # Syed Mohamed Alsagoff post (2026-10-26). Standard readings:
    "Kukup": "kˈuːkʊp",                  # Pulau Kukup, Johor - Malay "KOO-koop".
    "Abdulrahman": "ˌabdʊlɹˈɑːmən",      # Arabic name, "ab-dul-RAH-mun".
    "Bakar": "bˈɑːkɑː",                  # Sultan Abu Bakar of Johor, "BAH-kar".
    "Al-Sa'aidi": "ˌalsaˈiːdi",          # the Al-Sa'aidi Press, "al-sa-EE-dee".
    "Hadji": "hˈaʤi",                    # 1881 spelling of haji, "HA-jee".
    "Daoud": "dɑːˈuːd",                  # Hadji Daoud, Arabic Dawud, "dah-OOD".
    "Gullick": "ɡˈʌlɪk",                 # the historian J. M. Gullick.
    "Tunggal": "tˈʊŋɡɑːl",               # Bukit Tunggal - Malay "TOONG-gahl".
    "Osmanieh": "ˌɒsmɑːnˈiːjə",          # the Ottoman Order of the Osmanieh.
    "Tehrani": "tɛɹˈɑːni",               # the writer Faisal Tehrani.
    "Ramsar": "ɹˈamsɑː",                 # the Ramsar Convention.
    "wakaf": "wˈɑːkɑf",                  # Malay "WAH-kahf", an Islamic endowment.
    "madrasah": "mˈadɹəsə",              # "MAD-ruh-suh".
    "Alkaff": "alkˈɑːf",                 # Alkaff Mansion - "al-KAHF".
    "Alkaffs": "alkˈɑːfs",
    "Kayu": "kˈɑːjuː",                   # Jalan Kayu - Malay "KAH-yoo".
    # Exchange banks of Raffles Place post (2026-10-26). Standard reading:
    "Citibank": "sˈɪtibaŋk",              # "SIT-ee-bank".
    # Ghee Hin post (2026-10-26). Standard readings:
    "Tiandihui": "tjˌɛndiːhwˈA",         # Mandarin 天地会, "tyen-dee-HWAY".
    "Wynne": "wˈɪn",                     # M. L. Wynne, police officer and author.
    # Three-part name fused with even stress (see "Lim-Boon-Keng" above):
    "Ho-Ah-Yam": "hˌQ ˌɑː jˌam",
    # Sisters' Islands post (2026-10-26). Standard readings:
    "Subar": "sˈuːbɑː",                  # Pulau Subar Laut/Darat - Malay "SOO-bar".
    "darat": "dˈɑːɹat",                  # Malay "landward", "DAH-raht".
    "Minah": "mˈiːnɑː",                  # the legend's sisters, Malay "MEE-nah".
    "Linah": "lˈiːnɑː",                  # "LEE-nah".
    "Hantu": "hˈantuː",                  # Pulau Hantu, Malay "HUN-too".
    "Tekukor": "təkˈuːkɔː",              # Pulau Tekukor, Malay "tuh-KOO-kor".
    "Desmond": "dˈɛzmənd",
    # Alkaff Mansion post (2026-10-26). Standard readings:
    "Shaik": "ʃˈAk",                     # Arabic shaykh, "SHAKE".
    "Shaikh": "ʃˈAk",
    "Abubakr": "ˌabuːbˈakəɹ",            # Arabic Abu Bakr, "ah-boo-BAK-er".
    "Ingrams": "ˈɪŋɡɹəmz",               # Harold Ingrams, "ING-grumz".
    "Qu'aiti": "kuˈAti",                 # the Qu'aiti state, Arabic "koo-AY-tee".
    "Kathiri": "kaθˈiːɹi",               # the Kathiri state, Arabic "ka-THEE-ree".
    "l'Europe": "loʊˈɹɒp",               # Hotel de l'Europe, French "loh-ROP" (Mistral's reading, Chris's pick 2026-10-31).
    "Sennett": "sˈɛnɪt",                 # Sennett Realty, "SEN-it".
    "Hadhramaut": "hˌadɹəmˈWt",          # "had-ruh-MOWT", matching "Hadhrami".
    "Kampung": "kˈɑmpʊŋ",                # Malay "KAHM-pong".
    "godowns": "ɡˈQdWnz",                # "GOH-downz" - warehouses.
    # Post Office riot post (2026-10-26). Standard readings:
    "Walshe": "wˈɒlʃ",                   # Captain Walshe, the magistrate, "WOLSH".
    "Johnston's": "ʤˈɒnstənz",           # Johnston's Pier, "JON-stunz".
    "poorest": "pˈʊəɹɪst",               # superlative missed by misaki.
    # Gas pipelines post (2026-10-27). Standard readings (Malay, Indonesian, company names):
    "Batam": "bˈɑːtɑm",                  # Batam island, "BAH-tahm".
    "Senoko": "sənˈQkQ",                 # Senoko, "suh-NOH-koh".
    "Seraya": "səɹˈɑːjə",                # Pulau Seraya, "suh-RAH-yuh".
    "PowerSeraya": "pˈWə səɹˈɑːjə",      # YTL PowerSeraya, "power suh-RAH-yuh".
    "Petronas": "pətɹˈQnəs",             # "puh-TROH-nus".
    "Gudang": "ɡˈuːdɑŋ",                 # Pasir Gudang, "GOO-dahng".
    "Natuna": "nɑːtˈuːnə",               # "nah-TOO-nuh".
    "Conoco": "kˈɒnəkQ",                 # "CON-uh-koh".
    "Pertamina": "pˌɜːtəmˈiːnə",         # "per-tuh-MEE-nuh".
    "SembGas": "sˈɛmbɡas",               # "SEMB-gas".
    "Grissik": "ɡɹˈɪsɪk",                # "GRISS-ik".
    "liquefied": "lˈɪkwɪfId",            # past tense missed by misaki.
    "Migas": "mˈiːɡɑs",                  # SKK Migas, "MEE-gahs".
    "Laffan": "ləfˈɑːn",                 # Ras Laffan, Arabic "luh-FAHN".
    # Public Utilities Board, "P-U-B", per Chris (2026-10-27); misaki read it as the word "pub".
    # Same letter-by-letter stress as "PAP" (pˌiːˌApˈiː), which Chris picked by ear.
    "PUB": "pˌiːjˌuːbˈiː",
    "PUB's": "pˌiːjˌuːbˈiːz",
    "Symington's": "sˈaɪmɪŋtənz",        # "SY-ming-tunz".
    "Desch": "dˈɛʃ",                     # "DESH".
    "Haneda": "hˌɑːnˈɛdə",               # "hah-NEH-dah".
    "Yata": "jˈɑːtə",                    # "YAH-tah".
    "Reyes": "ɹˈeɪjɛs",                  # "RAY-yes".
    "Tyersall": "tˈaɪəsɔːl",             # Singapore estate, "TIE-uh-sawl".
    "Marē": "mˈɑːɹeɪ",                  # 馬来, "MAH-ray".
    "ga": "ɡˈɑː",
    "aru": "ˈɑːɹuː",
    "Archey": "ˈɑːtʃi",                  # "AR-chee".
    "countrymen": "kˈʌntɹimən",
    # Three-part name fused with even stress (see "Lim-Boon-Keng" above):
    "Lim-Beng-Quan": "lˌɪm bˌɛŋ kwˌɑːn",
    "Ong-Ewe-Hai": "ˌɒŋ jˌuː hˌI",
    "Ong-Tiang-Swee": "ˌɒŋ tjˌɑŋ swˌiː",
    "Ong-Siew-Eng": "ˌɒŋ sjˌuː ˌɛŋ",
    "Lim-Eng-Moh": "lˌɪm ˌɛŋ mˌO",
    "Chee-Swee-Cheng": "ʧˌiː swˌiː ʧˌɛŋ",
    "Choy-Khun-Heng": "ʧˌY kˌʊn hˌɛŋ",
    "Lee-Choon-Guan": "lˌiː ʧˌuːn ɡwˌɑːn",
    "Lim-Peng-Siang": "lˌɪm pˌɛŋ sjˌɑːŋ",
    "Wong-Ah-Fook": "wˌɒŋ ˌɑː fˌʊk",
    "Low-Peng-Yam": "lˌQ pˌɛŋ jˌam",
    "Seow-Poh-Leng": "sjˌW pˌQ lˌɛŋ",  # "syow-poh-leng", Chris's pick 2026-10-01 (scratch/br/samples/).
    # Fused key, paired with the ABBREVIATION_EXPANSIONS rewrite below.
    # Chris's ear-pick 2026-09-29 (scratch/rc/samples/lau-pa-sat/).
    "Lau-Pa-Sat": "lˈaʊ pˈɑː sˈɑːt",   # "LOW-pah-SAHT".
    # Barings 1995 post.
    "Leeson": "lˈiːsᵊn",              # "LEE-sun".
    "Leeson's": "lˈiːsᵊnz",
    "Nikkei": "nˈɪkA",                # "NICK-ay".
    "Kobe": "kˈQbA",                  # the city: "KOH-bay", not "KOH-bee".
    "Bishopsgate": "bˈɪʃəpsɡˌAt",
    "Dhabi": "dˈɑːbi",                # Abu Dhabi.
    "Waterhouse": "wˈɔːtəhˌWs",       # Price Waterhouse.
    "Kellogg": "kˈɛlɒɡ",
    "Société": "sˌɒsjAtˈA",           # French: "so-syay-TAY".
    "Générale": "ʒˌAnAɹˈɑːl",         # "zhay-nay-RAHL".
    "Jérôme": "ʒAɹˈQm",               # "zhay-ROHM".
    "Kerviel": "kɜːvjˈɛl",            # "ker-VYEL".
    "Kweku": "kwˈɛkuː",               # Akan day-name, "KWEH-koo".
    "Adoboli": "ˌadəbˈQli",           # "ah-doh-BOH-lee".
    "SIMEX": "sˈImɛks",               # "SIGH-mex", Chris's pick 2026-10-02 (scratch/bb/samples/simex/).
    # Progressive Party post batch (2026-10-03). Single obvious readings:
    "Silva": "sˈɪlvə",                # "SIL-vuh" - Claude da Silva.
    "Paglar": "pˈaɡlɑː",              # "PAG-lar" - C. J. Paglar.
    "Menon": "mˈAnən",                # "MAY-nun" - Vilasini Menon (Malayalam name).
    "UMNO": "ˈʌmnO",                  # "UM-no", said as a word, as in Malaysia.
    "PAP": "pˌiːˌApˈiː",              # People's Action Party, "P-A-P", per Chris (2026-10-19); misaki read it as "pap". Chris picked D by ear (2026-10-20): HDB-style stress; pˌiːˌAˈpiː sounded like four syllables through the clone.
    # Four ambiguous names, ear-picked by Chris (2026-10-03) from samples in
    # scratch/pp/samples/<word>/ - candidate 1 of 3 each.
    "Samat": "sˈɑmɑt",                # "SAH-maht" - Dr Abdul Samat.
    "Kulasingha": "kˌʊləsˈɪŋɡə",      # "koo-luh-SING-guh" - H. J. C. Kulasingha.
    "Vilasini": "vɪlˈɑːsɪni",         # "vi-LAH-si-nee" - Vilasini Menon.
    "Rochore": "ɹˈOʧɔː",              # "ROH-chor" - the 1955 constituency (today's Rochor).
    # Three-part names fused with even stress (see "Lim-Boon-Keng" above):
    "Thio-Chan-Bee": "tˌiO ʧˌan bˌiː",
    "Lim-Yew-Hock": "lˌɪm jˌuː hˌɒk",
    "Tan-Eng-Joo": "tˌan ˌɛŋ ʤˌuː",
    # UOB post batch (2026-10-03). Single obvious Hokkien readings:
    "Kheng": "kˈɛŋ",                  # "KENG" - Wee Kheng Chiang.
    "Piah": "pˈiːɑ",                  # "PEE-ah" - Ong Piah Teng.
    "Teng": "tˈɛŋ",                   # "TENG".
    "Chua": "ʧˈuːə",                  # "CHOO-ah" - Chua Keh Hai.
    "Keh": "kˈɛ",                     # "KEH".
    "Ying": "jˈɪŋ",                   # "YING" - Lien Ying Chow.
    "Bian": "bˈiːɑn",                 # "BEE-an" - Bian Chiang Bank.
    # Three-part names fused with even stress (see "Lim-Boon-Keng" above):
    "Wee-Cho-Yaw": "wˌiː ʧˌO jˌɔː",
    "Ong-Piah-Teng": "ˌɒŋ pˌiːɑ tˌɛŋ",
    "Chua-Keh-Hai": "ʧˌuːə kˌɛ hˌI",
    "Aw-Boon-Haw": "ˌɔː bˌuːn hˌɔː",
    # Four ambiguous readings, ear-picked by Chris (2026-10-03) from samples in
    # scratch/uob/samples/<word>/ - candidate 1 of 3 each.
    "Wee-Kheng-Chiang": "wˌiː kˌɛŋ ʧjˌaŋ",      # "chyang".
    "Wee-Kheng-Chiang's": "wˌiː kˌɛŋ ʧjˌaŋz",
    "Chiang": "ʧjˈaŋ",                          # same reading alone - the Bian Chiang Bank.
    "Wee-Ee-Cheong": "wˌiː ˌiː ʧjˌɒŋ",          # "chyong".
    "Lien-Ying-Chow": "lˌiən jˌɪŋ ʧˌW",         # "LEE-en".
    "Karimun": "kəɹˈiːmʊn",                     # "kuh-REE-moon" - the Indonesian island.
    # Forts post (2026-10-04): single-reading fixes for words misaki doesn't know.
    "Blakang": "blˈɑːkɑŋ",          # "BLAH-kahng" - Pulau Blakang Mati, now Sentosa.
    "Mati": "mˈɑːti",               # "MAH-tee".
    "Anderson": "ˈændəɹsən",        # the surname.
    "summed": "sˈʌmd",
    "Battlebox": "bˈætᵊlbɒks",      # the Fort Canning bunker.
    "Lee-Keng-Yan": "lˌiː kˌAŋ jˌɑːn",   # fused, even stress; "Keng" and "Yan" as above.
    # Three ambiguous readings, ear-picked by Chris (2026-10-04) from samples in
    # scratch/fort-palmer-fort-canning-and-the-forts-that-guarded-a-free-port/ -
    # candidate 1 of 3 each.
    "Siloso": "sɪlˈOsO",            # "si-LOH-soh" - Fort Siloso, Sentosa.
    "Serapong": "səɹˈɑːpɒŋ",        # "suh-RAH-pong" - Fort Serapong, Sentosa.
    "Tan-Keong-Saik": "tˌan kiˌɒŋ sˌAk",  # "SAYK".
    # Yokohama Specie Bank post (2026-10-05): single-reading fixes.
    "Shimbun": "ʃˈɪmbʊn",          # "SHIM-boon" - the Syonan Shimbun.
    "Jukichi": "ʤˈuːkiʧi",         # "JOO-kee-chee" - Jukichi Okada.
    "Mutoh": "mˈuːtO",             # "MOO-toh".
    "Ishii": "iʃˈiː",              # "ee-SHEE" - Yasuo Ishii.
    "Deoli": "dˈAoli",             # "DAY-oh-lee" - the internment camp in Rajasthan.
    # Ear-picked by Chris (2026-10-05) from samples in
    # scratch/the-yokohama-specie-bank-japans-bank-in-prewar-singapore/:
    "Meyer": "mˈAəɹ",              # c2 "MAY-er" - Meyer Chambers.
    # c1: Japanese names with light, even stress, closer to Japanese.
    "Nakamura": "nˌɑkɑmˌuɹɑ",
    "Unagami": "ˌunɑɡˌɑmi",
    "Yasuo": "jˌɑsuˌO",
    "Okada": "ˌOkɑdˌɑ",
    # Lien Ying Chow post (2026-10-06): single-reading fixes.
    "Lien": "lˈiən",               # "LEE-en", as in Lien-Ying-Chow (misaki reads the English "lien", "leen").
    "Lien's": "lˈiənz",
    "great-granduncle": "ɡɹˌAt ɡɹˈændʌŋkᵊl",
    "Thye": "tˈI",                 # "TIE" - Kian Thye, the ship chandler (Hokkien aspirated t).
    "Kai-shek": "kˌI ʃˈɛk",        # Chiang Kai-shek, the usual English reading.
    "Tan-Sia-Kuang": "tˌan sˌiːɑ kwˌɑŋ",   # fused, even stress.
    "Tan-Lark-Sye": "tˌan lˌɑːk sˌI",       # "SYE".
    "Loke-Wan-Tho": "lˌOk wˌɑn tˌO",
    "Tay-Woo-Seng": "tˌA wˌuː sˌɛŋ",
    "How-Wan-Hong": "hˌW wˌɑn hˌɒŋ",
    "Kenzo": "kˌɛnzˌO",            # light, even stress, closer to Japanese (as for the YSB names).
    "Tange": "tˌɑŋɡˌA",
    # Ear-picked by Chris (2026-10-07) from samples in
    # scratch/lien-ying-chow-the-banker-who-escaped-to-chongqing/ - candidate A of each:
    "Dapu": "dˈɑːpuː",             # "DAH-poo" (pinyin Dabu has an unaspirated p).
    "Chi-Owyang": "ʧˌiː ˌOjˈɑŋ",   # "chee oh-YANG" - Chi Owyang, from Ouyang.
    # Nanyang volunteers post (2026-10-07): single-reading fixes.
    "Nanyang-Siang-Pau": "nˌanjˌaŋ sjˌɑːŋ pˌW",   # the newspaper; "Pau" = "pow".
    "Tan-Kah-Kee": "tˌan kˌɑː kˌiː",              # fused, even stress.
    "Sun-Yat-Sen": "sˌʊn jˌat sˈɛn",              # as "Yat-sen" above.
    "Lim-Chu-Kang": "lˌɪm ʧˌuː kˌɑŋ",
    "Li-Yuemei": "lˌiː ywˌɛ mˌA",                 # Mandarin Yuèméi, light even stress.
    "Hua-Mulan": "hwˌɑ mˈuːlɑn",
    "Mitter": "mˈɪtəɹ",                           # Rana Mitter, the historian.
    "Dalforce": "dˈælfɔːɹs",
    "Dalley": "dˈæli",
    # Ear-picked by Chris (2026-10-07) from samples in
    # scratch/the-nanyang-volunteer-drivers-of-the-burma-road-1939/ - candidate A of 3:
    "Lashio": "lˈæʃiO",            # "LASH-ee-oh", the usual English reading.
    # $50 million gift post (2026-10-08): single-reading fixes, the usual English readings.
    "Mamoru": "mˈɑːmɔːɹuː",        # "MAH-maw-roo" - Mamoru Shinozaki.
    "Shinozaki": "ʃˌinəzˈɑːki",    # "shee-noh-ZAH-kee".
    "Tomoyuki": "tˌOmOjˈuːki",     # "toh-moh-YOO-kee".
    "Yamashita": "jˌɑːməʃˈiːtə",   # "yah-mah-SHEE-tah".
    # Ear-picked by Chris (2026-10-08) from samples in
    # scratch/the-50-million-gift-of-1942-tan-yeok-seong/ - candidate A of 3:
    "Tan-Yeok-Seong": "tˌan jˌɔk sjˌɔŋ",   # "tan yok syong", close to Hokkien Io̍k-siông; fused, even stress.
    # Endau settlement post (2026-10-09): single-reading fixes.
    "Tan-Ean-Teck": "tˌan ˌiːən tˌɛk",       # fused, even stress; "Ean" as Tan Ean Kiam above.
    "Wan-Leong-Gay": "wˌɑn lˌiɒŋ ɡˌA",       # the Endau settler interviewed by the National Archives.
    "Huang-Qiuhong": "hwˌɑŋ ʧjˌoʊ hˈʊŋ",     # Mandarin Huáng Qiūhóng.
    "Negri": "nˈɛɡɹi",                      # Negri Sembilan, the older spelling of Negeri.
    "Sembilan": "səmbˈiːlən",
    "Eaton": "ˈiːtᵊn",                      # Clay Eaton, the historian.
    "katis": "kˈatiz",                      # "KAT-eez", the "ca" of "cat" (ear-picked by Chris, 2026-10-09); kati, about 0.6 kg.
    "kangkong": "kˈɑŋkɒŋ",                  # "KAHNG-kong", water spinach.
    "beansprouts": "bˈiːnspɹWts",
    "Adrien": "ˈAdɹiən",                    # Bishop Adrien Devals.
    # Ear-picked by Chris (2026-10-09) from samples in
    # scratch/new-syonan-the-endau-settlement-1943-*/ - candidate A of each:
    "Endau": "ˈɛndW",                       # "EN-dow".
    "Bahau": "bˈɑːhW",                      # "BAH-how".
    "Bahau's": "bˈɑːhWz",
    "Devals": "dəvˈɑːl",                    # "deh-VAHL", French, final s silent.
    "Po-Leung-Kok": "pˌO ljˌʊŋ kˌɒk",       # "poh-LYOONG-kok", fused, even stress.
    "Po-Leung-Kuk": "pˌO ljˌʊŋ kˌʊk",       # "poh-LYOONG-kook", fused, even stress - the "Kuk" spelling used in the Wee Bin post (2026-11-01); Chris ear-picked the fused sample over the per-word reading.
    "Leong": "ljˈɒŋ",                  # "LYONG" - Hong Leong. The real narration read it "le-urn" (no lexicon entry); Wee Bin post (2026-11-01), Chris ear-picked sample C - the "o" comes through.
    "S'pore": "ˈsɪŋəpɔː",              # read in full, as "Singapore" - the Malaya Tribune headline in the Bank of China Building post (2026-11-01); Chris ear-picked sample A over "SPORE" and "ess-PORE". Straight apostrophe, as in the post text.
    # 1867 transfer post (2026-10-09): single-reading fixes.
    "Buckley": "bˈʌkli",                    # C. B. Buckley, the historian.
    "Cavenagh": "kˈavənə",                  # "KAV-uh-nuh", -agh silent as in Cavanagh.
    "Orfeur": "ˈɔːfə",                      # "OR-fer", Governor Orfeur Cavenagh.
    "Seah-Eu-Chin": "sˌiːə jˌuː ʧˌɪn",      # fused, even stress; "Seah" as above.
    "Hoo-Ah-Kay": "hˌuː ˌɑː kˌA",           # Whampoa's own name; fused, even stress.
    # Straits dollar post (2026-10-09): British money words, standard readings.
    "fourpence": "fˈɔːpəns",                # "FOR-puhns", as sixpence (sˈɪkspəns).
    "sevenpence": "sˈɛvᵊnpəns",
    "tenpence": "tˈɛnpəns",
    "Tan-Jiak-Kim": "tˌan dʒiˌɑk kˌɪm",      # fused, even stress; "Jiak" as above.
    # Change Alley post (2026-10-10): brand names, standard readings.
    "Delifrance": "dˈɛlifɹˌɑːns",           # "DELLY-frahns", the bakery-cafe chain.
    "Caltex": "kˈaltɛks",                   # "KAL-tex", Caltex House.
    "Hitachi": "hɪtˈɑːʧi",                  # "hi-TAH-chee", Hitachi Tower.
    # Remittance-houses post (2026-10-10): Mandarin terms and Hokkien/Teochew names.
    "qiaopi": "ʧjˈWpˌi",                    # qiaopi, "CHYOW-pee"; Chris kept this default (2026-10-10), A of 3.
    "qiaopiju": "ʧjˌWpiʤˈuː",               # qiaopiju, "chyow-pee-JOO".
    "shuike": "ʃwˈAkə",                     # shuike, "SHWAY-kuh".
    "huipi": "hwˈApi",                      # huipi, "HWAY-pee".
    "Jervois": "ʤˈɜːvɪs",                   # "JER-vis", as the governor's name was said.
    "Ellenborough": "ˈɛlənbəɹə",            # "EL-un-buh-ruh", Ellenborough Market.
    "Ong-Kong-Chang": "ˌɒŋ kˌɒŋ ʧˌaŋ",       # fused, even stress.
    "Ong-Kong-Teng": "ˌɒŋ kˌɒŋ tˌɛŋ",        # fused, even stress.
    "Lim-Ah-Tye": "lˌɪm ˌɑː tˌaɪ",          # fused, even stress.
    "Koh-Seow-Chuan": "kˌO sjˌW ʧwˌɑn",     # fused, even stress; "Seow" as "syow", Chris kept this default (2026-10-10).
    "Zhang-Huimei": "ʤˌɑŋ hwˌA mˌA",        # fused, even stress; Mandarin "jahng hway-may".
    # P. Govindasamy Pillai post (2026-10-10): Tamil names and places, Malay title.
    "Govindasamy": "ɡˌOvɪndəsˈɑːmi",         # Tamil Govindasamy, "go-vin-duh-SAH-mee"; Chris kept this default (2026-10-10).
    "Pillai": "pˈɪlI",                      # Tamil Pillai, "PILL-eye"; Chris kept this default (2026-10-10).
    "Pillai's": "pˈɪlIz",                   # possessive, same sound.
    "Koorainadu": "kˌuːɹInˈɑːdu",           # Koorainadu, "koo-rye-NAH-doo".
    "Mayavaram": "mˈɑːjəvəɹəm",             # Mayavaram, "MAH-yuh-vuh-rum".
    "Mayiladuthurai": "mˌIlˌɑːdutˈuɹI",     # Mayiladuthurai, "my-lah-doo-THOO-rye"; Chris kept this default (2026-10-10).
    "Tanjore": "tænʤˈɔːɹ",                  # "tan-JOR", the old Tanjore district.
    "Pakiriammal": "pˌɑːkiɹiˈɑːmɑːl",       # Pakiriammal, "pah-kee-ree-AHM-mahl"; Chris kept this default (2026-10-10).
    "saree": "sˈɑːɹi",                      # same as "sari", "SAH-ree".
    "Dhanalakshmi": "dˌʌnəlˈʌkʃmi",          # Dhanalakshmi, "dhun-uh-LUCK-shmee".
    "Campbell": "kˈæmbəl",                  # "KAM-bul", Campbell Lane.
    "Alvernia": "ælvˈɜːniə",                # "al-VER-nee-uh", Mount Alvernia Hospital.
    "Srinivasa": "ʃɹˌiːnivˈɑːsə",           # Srinivasa, "shree-nee-VAH-suh".
    "Perumal": "pˈɛɹumɑːl",                 # Tamil Perumal, "PEH-roo-mahl".
    "di-Pertuan": "dˌi pərtˈuːən",          # Malay Yang di-Pertuan Negara, "dee-per-TOO-un".
    "Ramakrishnan": "ɹˌɑːməkɹˈɪʃnən",       # "rah-muh-KRISH-nun".
    "Abdullah": "æbdˈʌlə",                  # "ab-DULL-uh", Munshi Abdullah.
    # Munshi Abdullah post (2026-10-11): Malay and Arabic names, Hikayat terms.
    "Abdullah's": "æbdˈʌləz",               # possessive, same sound.
    "Farquhar's": "fˈɑːkwəz",               # possessive of the ear-verified "FAR-kwuh".
    "Kadir": "kˈɑːdɪɹ",                     # Abdul Kadir, "KAH-dir".
    "Hikayat": "hɪkˈɑːjɑt",                 # Malay hikayat, "hi-KAH-yat".
    "Syed": "sˈIəd",                        # Syed, "SYE-ud"; Chris picked this by ear (2026-10-11).
    "Pangeran": "pɑŋəɹˈɑn",                 # Malay/Palembang title, "pah-nguh-RAHN"; Chris picked this by ear (2026-10-11).
    "Omar": "ˈQmɑː",                        # "OH-mah".
    "Malang": "mˈɑːlɑŋ",                    # Tanjong Malang, "MAH-lahng".
    "Thomsen": "tˈɒmsən",                   # Claudius Thomsen, "TOM-sun".
    "duit": "dˈuːɪt",                       # Malay copper coin, "DOO-it".
    "Infopedia": "ˌɪnfəpˈiːdiə",            # NLB's Infopedia, "in-fuh-PEE-dee-uh".
    "Keasberry": "kˈiːzbəɹi",               # Benjamin Keasberry, "KEEZ-buh-ree".
    "Jawi": "ʤˈɑːwi",                       # Jawi script, "JAH-wee".
    # Chris flagged 2026-10-11 (heard in the Abdullah video, not re-rendered):
    # the default "pə-HANG" should be "pə-HUNG", as Malay says it.
    "Pahang": "pəhˈʌŋ",
    "Pahang's": "pəhˈʌŋz",
    # Singapore Stone post (2026-10-12): the people who studied the stone,
    # Malay and Indonesian terms, and the Chola title read on it in 2019.
    "Badang": "bədˈʌŋ",                     # "bə-DUNG", like Pahang (Chris, by ear).
    "Sejarah": "sɪʤˈɑːɹə",                  # Sejarah Melayu, "si-JAH-ruh".
    "Melaka": "məlˈɑːkə",                   # "muh-LAH-kuh", not "muh-LAK-uh".
    "Montgomerie": "mᵊntɡˈʌməɹi",           # Dr William Montgomerie, as "Montgomery".
    "Stevenson": "stˈiːvᵊnsᵊn",
    "Stevenson's": "stˈiːvᵊnsᵊnz",
    "Drumgoole": "dɹʌmɡˈuːl",               # George Drumgoole Coleman, "drum-GOOL".
    "Laidlay": "lˈAdli",                    # J. W. Laidlay, "LAYD-lee".
    "Roy": "ɹˈY",                           # the barque Rob Roy.
    "Ceylonese": "sˌɛlənˈiːz",
    "Kawi": "kˈɑːwi",                       # the old script of Java, "KAH-wee".
    "Krom": "kɹˈɒm",                        # N. J. Krom.
    "Majapahit": "mˌɑːʤəpˈɑːhɪt",           # "mah-juh-PAH-hit".
    "Casparis": "kaspˈɑːɹɪs",               # J. G. de Casparis, "kas-PAH-ris".
    "Boechari": "buːkˈɑːɹi",                # Indonesian "oe" is "oo": "boo-KAH-ree".
    "Miksic": "mˈɪksɪk",                    # John Miksic, "MIK-sik".
    "Iain": "ˈiːən",
    "kesariva": "kˈAsəɹivə",
    "Parakesarivarman": "pˌaɹəkˌAsəɹivˈɑːmən",
    "I-Shiang": "ˌiː ʃjˈaŋ",
    "Francesco": "fɹanʧˈɛskQ",
    "Perono": "pɛɹˈQnQ",
    "Cacciafoco": "kˌaʧəfˈQkQ",             # "kah-chuh-FOH-koh".
    # Forbidden Hill post (2026-10-12): Malay, Indonesian and Mandarin names
    # from the history of Fort Canning, and the people who dug it.
    "Gadjah": "ɡˈaʤə",                      # Gadjah Mada University, "GAH-juh".
    "Mada": "mˈɑːdə",
    "Larangan": "ləɹˈɑːŋən",                # Bukit Larangan, "luh-RAH-ngun", no hard g.
    "duku": "dˈuːkuː",                      # the fruit, "DOO-koo".
    "Nila": "nˈiːlə",                       # Sang Nila Utama.
    "Utama": "uːtˈɑːmə",                    # "oo-TAH-muh", not "yoo-".
    "Wang": "wˈɑŋ",                         # Wang Dayuan, Mandarin "wahng".
    "Dayuan": "dˌɑːjuˈɑːn",                 # "dah-yoo-AHN", the same yuan as the dynasty.
    "Danmaxi": "dˌɑːnmɑːʃˈiː",              # Mandarin Danmaxi, "dahn-mah-SHEE".
    "Longyamen": "lˌʊŋjɑːmˈʌn",             # Mandarin Longyamen, "loong-yah-MUN".
    "Banzu": "bˌɑːndzˈuː",                  # Mandarin Banzu, "bahn-DZOO".
    "pancur": "pˈanʧʊə",                    # Malay "spring", "PAN-choor".
    "Callenfels": "kˈalənfɛls",             # P. V. van Stein Callenfels.
    "Winstedt": "wˈɪnstɛt",                 # Sir Richard Winstedt, "WIN-stet".
    "Natalie": "nˈatəli",
    "Civilisations": "sˌɪvɪlaɪzˈAʃᵊnz",     # Asian Civilisations Museum (British spelling).
    "kala": "kˈɑːlə",                       # the guardian face, Sanskrit "KAH-luh".
    "Hakim": "hˈɑːkɪm",                     # Wa Hakim, Malay "HAH-kim".
    "Padang": "pɑˈdɑŋ",                     # "pah-DAHNG" (Chris, by ear, sample-picked 2026-10-31: schwa version heard as "per-DUNG", pɑˈdʌŋ sample too light).
    "Palembang": "pəlˈɛmbʌŋ",               # "puh-LEM-bung".
    "Goh-Geok-Yian": "ɡˌQ ɡjˌɒk jˌɛn",      # Goh Geok Yian, fused with even stress; "Yian" as "yen" (Chris, by ear).
    # Eredia post (2026-10-13): Portuguese, Spanish, Dutch and Malay names from
    # the Straits of the 1600s.
    "Harbourmaster": "hˈɑːbəmˌɑːstə",
    "harbourmaster": "hˈɑːbəmˌɑːstə",
    "mapmaker": "mˈapmAkə",
    "Manuel": "manwˈɛl",
    "Godinho": "ɡuːdˈiːnjuː",
    "Erédia": "ɪɹˈɛdiə",                     # "ih-RED-ee-uh" (Chris, by ear).
    "Erédia's": "ɪɹˈɛdiəz",
    "Xabandaria": "ʃˌabəndəɹˈiːə",
    "Xebandaria": "ʃˌɛbəndəɹˈiːə",
    "Sabandaria": "sˌabəndəɹˈiːə",
    "shahbandar": "ʃˈɑːbandɑː",              # "SHAH-bun-dar" (Chris, by ear).
    "shahbandar's": "ʃˈɑːbandɑːz",
    "Sabander": "sˈabəndə",
    "Sabam": "sˈɑːbɑːm",
    "Sincapura": "sˌɪŋkəpˈʊəɹə",
    "Borschberg": "bˈɔːʃbɜːɡ",
    "João": "ʒwˈaʊ",
    "Aquaviva": "ˌakwəvˈiːvə",
    "Dona": "dˈQnə",
    "Elena": "ɛlˈɛnə",
    "Vessiva": "vəsˈiːvə",
    "Suppa": "sˈuːpə",
    "Cornelis": "kɔːnˈAlɪs",
    "Matelief": "mˈɑːtəliːf",
    "Alauddin": "ˌalaʊdˈiːn",
    "Riayat": "ɹiˈɑːjat",
    "Jacques": "ʒˈak",
    "Coutre": "kˈuːtɹə",
    "Ysla": "ˈiːslə",
    "Vieja": "vjˈAhə",
    "Paulo": "pˈaʊlQ",
    "Pereira": "pəɹˈAɹə",
    "Sawar": "sˈɑːwɑː",
    "André": "ɑːndɹˈA",
    "Furtado": "fʊətˈɑːdQ",
    "Mendonça": "mɛndˈɒnsə",
    "Heemskerck": "hˈAmskɛɹk",
    "Catarina": "kˌatəɹˈiːnə",
    "kraak": "kɹˈɑːk",
    "Grotius": "ɡɹˈQʃəs",
    "Liberum": "lˈɪbəɹəm",
    "Muda": "mˈuːdə",
    "Aceh": "ˈɑːʧA",
    "Acehnese": "ˌɑːʧAnˈiːz",
    "laut": "lˈaʊt",
    "Santa": "sˈantə",                      # the carrack Santa Catarina.
    "Hugo": "hjˈuːɡQ",                      # Hugo Grotius, the English "HYOO-goh".
    # Orang laut post (2026-10-13): Malay, Portuguese and personal names of the
    # sea people and the southern islands.
    "Laut": "lˈaʊt",
    "Çelates": "sɛlˈɑːtɛs",
    "selat": "səlˈɑːt",
    "Selat": "səlˈɑːt",
    "suku": "sˈuːkuː",
    "Gelam": "ɡəlˈʌm",                      # "guh-LUM", Chris by ear.
    "Biduanda": "bˌiːduːˈandə",
    "Parameswara": "pˌɑːɹəmɛswˈɑːɹə",
    "Tomé": "tuːmˈɛ",
    "Pires": "pˈiːɹɛs",
    "Bendahara": "bˌɛndəhˈɑːɹə",
    "Laksamana": "lˌaksəmˈɑːnə",
    "Mahmud": "mɑːmˈuːd",
    "Pulai": "pˈuːlaɪ",
    "Kadut": "kˈɑːdʊt",
    "pulau": "pˈuːlaʊ",
    "Semakau": "sˌɛməkˈaʊ",
    "Seking": "sˈɛkɪŋ",
    "Blangah": "blˈɑːŋə",
    "Rohani": "ɹəhˈɑːni",
    "Teck": "tˈɛk",
    "Firdaus": "fˈɪədaʊs",
    "Sani": "sˈɑːni",
    # Syonan Syoken post (2026-10-14): Japanese names of the Occupation's lotteries and officials,
    # and the 1942 winners.
    "Syoken": "ʃˈoʊkɛn",                 # "SHOH-ken" - matches Syonan; kunrei romanisation of shoken.
    "Domei": "dˈoʊmeɪ",                  # "DOH-may" - the Domei news agency.
    "Hara": "hˈɑːɹə",
    "Letchuman": "lˈɛʧuːmən",            # "LETCH-oo-mun", Chris by ear.
    "Chettiar": "ʧˈɛtiəɹ",               # "CHET-ee-ar" - matches Chettiars.
    "Ampang": "ˈɑːmpɑːŋ",
    "dhoby": "dˈQbi",                    # matches Dhoby.
    "Nakahira": "nˌɑːkɑːhˈiːɹə",
    "Konan": "kˈoʊnɑːn",                 # "KOH-nahn" - Konan Saiken.
    "Saiken": "sˈaɪkɛn",
    "kati": "kˈati",                        # "KAT-ee" - matches katis (Chris, by ear, 2026-10-09).
    "Engo": "ˈɛŋɡoʊ",
    "Nanpo": "nˈɑːnpoʊ",
    "Kaihatsu": "kˌaɪhˈɑːtsuː",
    "Kinko": "kˈɪŋkoʊ",
    # Tani Yutaka post (2026-10-14): Japanese and Malay names in the Harimau story.
    "Tani": "tˈɑːni",                    # "TAH-nee" - Japanese ta-ni.
    "Tani's": "tˈɑːniz",
    "Yutaka": "juːtˈɑːkə",               # "yoo-TAH-kah".
    "Harimau": "hˈɑːɹimˌaʊ",             # "HAH-ree-mow", Chris by ear (2026-10-14).
    "Malai": "məlˈaɪ",                   # "muh-LIE" - the occupation's spelling of Malaya.
    "Urakichi": "ˌuːɹɑːkˈiːʧi",
    "Mohammad": "moʊhˈaməd",             # matches misaki's Muhammad.
    "Yamada": "jəmˈɑːdə",
    "Shizuko": "ʃɪzˈuːkoʊ",              # "shi-ZOO-koh".
    "robbed": "ɹˈɒbd",                   # misaki is missing the past tense.
    "Yai": "jˈaɪ",                       # Hat Yai, "haht YIE".
    "Kamoto": "kəmˈoʊtoʊ",
    "Toshio": "tˈoʊʃioʊ",                # "TOH-shee-oh".
    "Manchukuo": "mˌanʧuːkwˈoʊ",         # "man-choo-KWOH".
    "Jitra": "ʤˈɪtɹə",
    "Kikan": "kˈiːkɑːn",                 # "KEE-kahn" - F Kikan.
    "Fujiwara": "fˌuːʤiwˈɑːɹə",
    "Iwaichi": "iːwˈaɪʧi",               # "ee-WHY-chee".
    "Shukan": "ʃˈuːkɑːn",
    "Asahi": "əsˈɑːhi",                  # "uh-SAH-hee".
    "Daiei": "dˈaɪeɪ",                   # "DIE-ay" - the Daiei film studio.
    "Marai": "məɹˈaɪ",                   # "muh-RYE" - Marai no Tora.
    "Nakata": "nəkˈɑːtə",
    "Bharu": "bˈɑːɹuː",                  # Kota Bharu.
    "Kaiketsu": "kˌaɪkˈɛtsuː",
    "Harimao": "hˌɑːɹimˈaʊ",             # "hah-ree-MOW" - Japanese spelling of the nickname.
    "Teater": "teɪˈɑːtə",                # Malay "tay-AH-ter" - Teater Ekamatra.
    "Ekamatra": "ˌɛkəmˈɑːtɹə",
    # Learning Nippon-go post (2026-10-14): Japanese words from the Occupation's
    # language drive, read as the romaji spells them (kunrei spellings such as
    # Sinbun, Syokyu and Gekizyo read like the Hepburn shinbun, shokyu, gekijo).
    "Ohayo": "oʊhˈɑːjoʊ",                # "oh-HAH-yoh".
    "gozaimasu": "ɡˌoʊzaɪmˈɑːs",         # "goh-zai-MAHS", final u silent.
    "Arigato": "ˌɑːɹiɡˈɑːtoʊ",           # "ah-ree-GAH-toh".
    "Ikaga": "ikˈɑːɡə",                  # "ee-KAH-gah".
    "desu": "dˈɛs",                      # "DESS", final u silent.
    "Masuji": "məsˈuːʤi",                # "mah-SOO-jee".
    "kurisumasu": "kˌʊɹisʊmˈɑːs",        # "koo-ree-soo-MAHS" (Christmas).
    "nodo": "nˈoʊdoʊ",
    "kataru": "kətˈɑːɹuː",
    "kippu": "kˈɪpuː",
    "koo-ree-soo-mah-soo": "kˌuːɹiːsˌuːmˈɑːsuː",  # the 1942 lesson's own pronunciation guide.
    "Manabe": "mənˈɑːbeɪ",               # "mah-NAH-beh" (learn).
    "Tukae": "tsʊkˈɑːeɪ",                # "tsoo-KAH-eh" (use), kunrei for tsukae.
    "Nippongo": "nˈɪpɒŋɡoʊ",             # as "Nippon-go".
    "Tokubetu-si": "tˌoʊkuːbˈɛtsuːʃi",   # "toh-koo-BET-soo-shee" (tokubetsu-shi).
    "Futu": "fˈuːtsuː",                  # "FOO-tsoo" (futsu).
    "Gakko": "ɡˈɑːkoʊ",                  # "GAHK-koh" (school).
    "Gakuen": "ɡˈɑːkuːɛn",               # "GAH-koo-en".
    "Jinbo": "ʤˈɪmboʊ",                  # "JIM-boh".
    "Kotaro": "kˈoʊtɑːɹoʊ",              # "KOH-tah-roh".
    "Toa": "tˈoʊə",                      # "TOH-ah" (Dai Toa, Greater East Asia).
    "Gekizyo": "ɡˈɛkiʤoʊ",               # "GEH-kee-joh" (gekijo, theatre).
    "Gunseikanbu": "ɡˌʊnseɪkˈɑːnbuː",    # "goon-say-KAHN-boo".
    "Kokugo": "kˈoʊkuːɡoʊ",              # "KOH-koo-goh".
    "Sinbun": "ʃˈɪnbʊn",                 # "SHIN-boon" - matches Shimbun.
    "Syokyu": "ʃˈoʊkjuː",                # "SHOH-kyoo" - matches Syonan.
    "Chukyu": "ʧˈuːkjuː",                # "CHOO-kyoo".
    "Jyokyu": "ʤˈoʊkjuː",                # "JOH-kyoo".
    "Tokkyu": "tˈɒkjuː",                 # "TOCK-kyoo".
    "Kenshu": "kˈɛnʃuː",                 # "KEN-shoo".
    "Ibuse": "iːbˈuːseɪ",                # "ee-BOO-seh", Chris's ear-pick (A).
    "Nihongo": "nihˈɒŋɡoʊ",              # "nee-HON-goh", Chris's ear-pick (A).
    # Horsburgh Lighthouse post (Horsburgh and Branca: ear-pick B for both):
    "Horsburgh": "hˈɔːsbɜːɡ",            # "HORSE-burg".
    "Branca": "bɹˈɑːŋkɑː",               # "BRAHNG-kah", Portuguese "white".
    "Pedra": "pˈɛdɹə",                   # "PED-ruh", Portuguese "stone".
    "Zetland": "zˈɛtlənd",               # "ZET-lund", the Masonic lodge.
    "Putih": "pˈuːti",                   # Malay "white" - "POO-tee".
    "Puteh": "pˈuːteɪ",  # Chris ruling 2026-11-28: "pu tay not pu tee" (ear-verified)
    "Dourado": "dʊɹˈɑːdoʊ",              # Portuguese ship name - "doo-RAH-doh".
    "quarrymen": "kwˈɒɹimən",            # "KWORR-ee-men".
    "Bintan": "bˈɪntɑn",                 # "BIN-tahn", the Riau island.
    "Johore": "ʤəhˈɔːɹ",                 # old spelling of Johor - "juh-HOR".
    "Choah-Ah-Lam": "ʧwˌɑː ˌɑː lˌɑːm",    # fused, even stress.
    # Interned in India post (Inge and Kusalasaya: ear-pick A for both):
    "Inge": "ˈɪŋ",                       # "ING", Norah Inge
    "Kusalasaya": "kˌuːsɑːlɑːsˈɑːjɑː",   # "koo-sah-lah-SAH-yah", from the spelling
    "Fukuda": "fuːkˈuːdɑː",              # "foo-KOO-dah"
    "Kurahachi": "kˌuːɹɑːhˈɑːʧiː",       # "koo-rah-HAH-chee"
    "Echigoya": "ˌɛʧiːɡˈQjɑː",           # "eh-chee-GOH-yah", the kimono store
    "Mitsui": "mˈiːtsuːiː",              # "MEET-soo-ee"
    "Mussoorie": "məsˈʊəɹiː",            # "muh-SOOR-ee", the hill station
    "Karuna": "kɑːɹˈuːnɑː",              # "kah-ROO-nah"
    "Lourenço": "ləɹˈɛnsQ",              # "luh-REN-soh", Lourenço Marques
    "Marques": "mˈɑːkɛʃ",                # "MAR-kesh" (not "marks")
    "kachi-gumi": "kˈɑːʧiː ɡˈuːmiː",     # "KAH-chee GOO-mee", victory group
    "make-gumi": "mˈɑːkeɪ ɡˈuːmiː",      # "MAH-keh GOO-mee", defeat group
    "Rajagopalachari": "ɹˌɑːʤəɡˌQpɑːlˈɑːʧəɹiː",  # "rah-juh-goh-pah-LAH-chuh-ree"
    # John Turnbull Thomson post (2026-10-17):
    "mapped": "mˈapt",                   # plain past tense, no misaki entry - same gap as "tapped"
    "quarried": "kwˈɒɹɪd",               # "KWOR-id", like "carried"/"married"
    "Tioman": "tiˈQmɑn",                 # Pulau Tioman, Malay "tee-OH-mahn"
    "Ranfurly": "ɹˈanfɜːli",             # "RAN-fur-lee", the Central Otago town
    "Glororum": "ɡlˈɔːɹəɹəm",            # "GLOR-uh-rum", his Northumberland birthplace; Chris picked A by ear (2026-10-17)
    # Thomas Dunman post (2026-10-18):
    "Dunman": "dˈʌnmən",                  # "DUN-mun"; Chris picked A by ear (2026-10-18)
    "Dunman's": "dˈʌnmənz",               # possessive, needs its own entry.
    "Dyce": "dˈIs",                       # Martin Dyce & Co. - rhymes with "dice".
    "headcloth": "hˈɛdklɒθ",
    "kōban": "kˈQban",                    # Japanese police box, "KOH-ban".
    "Tan-Tock-Seng": "tˌan tˌɒk sˌɛŋ",    # fused, even stress.
    "Cheang-Hong-Lim": "ʧiˌaŋ hˌɒŋ lˌɪm",  # fused, even stress; "Cheang" as above.
    # Ya'acob Mohamed post (2026-10-18). "Ya'acob" is rewritten to "Yaacob" below.
    "Yaacob": "jˈɑːkɒb",                  # "YAH-kob"; Chris picked A by ear (2026-10-18)
    "Yaacob's": "jˈɑːkɒbz",               # possessive, needs its own entry.
    "Mohamed": "məhˈamɪd",               # as "Mohammed" above.
    "Pisang": "pˈisaŋ",                   # Sungai Pisang, "PEE-sahng".
    "Malim": "mˈɑːlɪm",                   # Tanjong Malim, "MAH-lim".
    "Madrasah": "madɹˈɑsə",               # "mah-DRAH-suh".
    "Khairiyah": "kaɪɹˈijə",              # "kai-REE-yuh".
    "Angkatan": "aŋkˈɑtan",               # Angkatan Pemuda Insaf.
    "Pemuda": "pəmˈuda",
    "Insaf": "ˈinsɑf",
    "Ahmad": "ˈɑmɑd",                     # "AH-mahd".
    "Jabri": "dʒˈɑbɹi",
    "Akib": "ˈɑkɪb",
    "Sebarok": "səbˈɑɹɒk",                # Pulau Sebarok, "suh-BAH-rok".
    "Esso": "ˈɛsQ",                       # the oil company, "ESS-oh".
    "Ubi": "ˈubi",                        # Kampong Ubi, "OO-bee".
    "lobbied": "lˈɒbid",
    "Aljunied": "ˈaldʒunˌid",             # "AL-joo-need".
    "Sikatuna": "sˌikatˈuna",             # Order of Sikatuna.
    "Al-Azhar": "alˈɑzhɑɹ",               # "al-AZ-har".
    "Gamal": "ɡamˈɑl",                    # Nasser, Egyptian "ga-MAHL".
    "Abdel": "ˈabdɛl",
    "Nasser": "nˈasəɹ",
    "Sepak": "sˈɛpak",                    # sepak takraw, "SEH-pahk TAH-krow".
    "Takraw": "tˈakɹW",
    "Lembaga": "ləmbˈɑɡə",                # Lembaga Biasiswa Kenangan Maulud.
    "Biasiswa": "bˌiasˈiswə",
    "Kenangan": "kənˈɑŋan",
    "Maulud": "mˈWlud",
    "Bahar": "bˈɑhɑɹ",                    # Jalan Bahar.
    "Hasmah": "hˈɑsmə",
    "binti": "bˈɪnti",
    "Awang": "ˈɑwɑŋ",
    "Sulaiman": "sˌulaɪmˈɑn",
    "Jeem": "dʒˈim",
    "Ghani": "ɡˈɑni",
    "Yong-Nyuk-Lin": "jˌɒŋ njˌʊk lˌɪn",  # fused, even stress.
    # Tanjong Katong post (2026-10-18). "Choa Kim Keat" is rewritten to "Choa-Kim-Keat" below.
    "Choa-Kim-Keat": "ʧwˌɑː kˌɪm kjˌət",    # fused, even stress; "Keat" a quick "kyuht"; Chris picked G by ear (2026-10-18)
    "Choa-Kim-Keat's": "ʧwˌɑː kˌɪm kjˌəts",  # possessive, needs its own entry.
    "Ville": "vˈɪl",                      # "Dunman Ville", the holiday cottages; English "vill".
    "Adelphi": "ədˈɛlfi",                 # the Adelphi Hotel, "uh-DEL-fee".
    "jutted": "ʤˈʌtɪd",
    "Eric": "ˈɛɹɪk",
    "Sarkies": "sˈɑːɹkiz",                # the Armenian hotel brothers, "SAR-keez".
    # Manasseh Meyer post (2026-10-19).
    "Vue": "vjˈuː",                       # "Belle Vue", his Oxley Rise house, "bel VYOO".
    "Braddell": "bɹˈadəl",                # Thomas Braddell, "BRAD-el".
    "Bidwell": "bˈɪdwɛl",                 # the architect R. A. J. Bidwell.
    "Ballas": "bˈaləs",                   # the Jacob Ballas Centre, "BAL-us".
    "Dunearn": "dʌnˈɜːn",                 # Dunearn Road, "dun-ERN".
    "Maghain": "maɡˈɛn",                  # Maghain Aboth, "mah-GEN"; default kept (2026-10-19)
    "Aboth": "abˈɒt",                     # Maghain Aboth, "ah-BOT"; default kept (2026-10-19)
    "Chesed-El": "hˈɛsɛd ˈɛl",            # "HEH-sed el"; default kept (2026-10-19)
    # Blakang Mati post (2026-10-20). "Chia Thye Poh", "Kim Jong Un" and "Tua Pek Kong" are fused below.
    "Blacanmati": "blˌɑːkɑnmˈɑːti",       # Eredia's 1604 spelling of Blakang Mati, read the same way.
    "Imbiah": "ˈɪmbiːə",                  # "IM-bee-ah" - Mount Imbiah, Sentosa; Chris picked A by ear (2026-10-20).
    "laundrymen": "lˈɔːndɹimən",
    "Kashima": "kaʃˈiːma",                # "ka-SHEE-ma" - the Japanese name for the island; Chris picked A by ear (2026-10-20).
    "Berhala": "bəɹhˈɑːlə",               # "ber-HAH-luh" - Berhala Reping, Malay.
    "Yeo": "jˈO",                         # "YOH" - the Yeo clan (Hokkien surname).
    "Yeos": "jˈOz",
    "Meishan": "mˌAʃˈɑːn",                # "may-SHAHN" - Meishan village, Fujian.
    "Dongshan": "dˌʊŋʃˈɑːn",              # "doong-SHAHN" - Dongshan county.
    "Zhao'an": "ʤˌaʊˈɑːn",                # "jow-AHN" - the Zhao'an variety of Hokkien.
    "Hari": "hˈɑːɹi",                     # "HAH-ree" - Hari Raya.
    "Hwa": "hwˈɑː",                       # "HWAH" - Sin Hwa school.
    "surau": "sˈuːɹaʊ",                   # "SOO-row" - a Malay prayer house.
    "Choe": "ʧˈO",                        # "CHOH" - Alan Choe, the planner; Chris picked A by ear (2026-10-20).
    "Barisan": "bɑːɹˈiːsɑn",              # "bah-REE-sun" - Barisan Sosialis.
    "Sosialis": "sˌOsiˈɑːlɪs",            # "soh-see-AH-lis".
    "Donald": "dˈɒnəld",
    "Tussauds": "təsˈɔːdz",               # "tuh-SAWDZ" - Madame Tussauds.
    "Chia-Thye-Poh": "ʧjˌɑː tˌI pˌO",      # fused, even stress: "chyah tie poh".
    "Kim-Jong-Un": "kˌɪm ʤˌʊŋ ˌʊn",        # fused, even stress.
    "Tua-Pek-Kong": "tˌuːə pˌɛk kˌɒŋ",     # fused, even stress - the deity.
    # Hotel de l'Europe post (2026-10-31): French and other names —
    # Seven's preliminary pass, NOT ear-verified yet.
    "d'Europe": "doʊˈɹɒp",                       # "doh-ROP", aligned with l'Europe "loh-ROP".
    "l'Esperance": "lˌɛspəˈrɑːns",              # "less-peh-RAHNSS", French /ɛs.pe.ʁɑ̃s/.
    "Casteleyns": "kˈɑːstəlAnz",                # Flemish, "KAH-stuh-layns" (from kastelein, a castellan).
    "Dutronquoy": "djuːtrɒnˈkwɑː",              # "dew-tron-KWAH".
    "Hjelmstrom": "jˈɛlmstrəm",                 # Swedish, "YELM-strum".
    "Nassim": "nəˈsiːm",                        # "nah-SEEM" — Nissim Nassim Adis.
    "Adis": "əˈdiːs",                           # "ah-DEES".
    "Howrah": "hˈaʊrə",                         # "HOW-rah".
    "Esplanade": "ˌɛspləˈnɑːd",                 # "es-pluh-NAHD".
    "Oliveiro": "ˌɒlɪvˈɪərəʊ",                  # Claude Oliveiro, "ol-iv-EER-oh".
    "Kipling": "kˈɪplɪŋ",                       # Rudyard Kipling — insurance if the lexicon lacks it.
    # Pulau Semakau post (2026-11-10) - proposed by Seven pre-1.1 from standard Malay/name pronunciations; NOT ear-verified yet.
    "Sakeng": "sɑːkˈɛŋ",  # sah-KENG
    "kampong": "kˈɑːmpɔːŋ",  # KAHM-pong
    "Orang": "ˈɔːɹɑːŋ",  # AW-rahng
    "penghulu": "pəŋhˈuːluː",  # peng-HOO-loo
    "kolek": "kˈɔːlɛk",  # KOH-lehk
    "Bukom": "bʊkˈɒm",  # boo-KOM
    "Sidek": "sidˈɛk",  # see-DEK
    "Saniff": "sɑːnˈiːf",  # sah-NEEF
    "Kanwaljit": "kənwˈɑːldʒiːt",  # kun-WAHL-jeet
    "Soin": "sˈɔɪn",  # SOYN
    "Jian": "dʒiˈɑːn",  # jee-AHN
    "REIDS": "ɹˈiːdz",  # REEDS, the microgrid testbed; all-caps token, said as a word
    "NEWSand": "nˈuːsænd",  # Chris's ruling 2026-11-10: spoken as "new sand"
    "TREASURES": "tɹˈɛʒəz",  # Chris's ruling 2026-11-10: spoken as the word "treasures" (deliberate pun in the acronym)
    # Pulau Semakau 1.1 dry-run flags (2026-11-10) - readings proposed by Seven; NOT ear-verified yet.
    "Bte": "bˈɪnte",  # BIN-teh, from binte
    "bakau": "bˈɑːkaʊ",  # BAH-kow
    "Pangkil": "pˈɑːŋkɪl",  # PAHNG-kil
    "sepak": "sˈɛpɑːk",  # SEH-pahk
    "takraw": "tˈɑːkɹɑːʊ",  # TAHK-row
    "Imah": "ˈiːmɑːh",  # EE-mah
    "Pemping": "pˈɛmpɪŋ",  # PEM-ping
    "terakhir": "təɹˈɑːhɪr",  # teh-RAH-heer
    "Saniah": "sɑːnˈiːɑːh",  # sah-NEE-ah
    "Yatim": "jˈɑːtɪm",  # YAH-tim
    "non-incinerable": "nˌɒnɪnsˈɪnəɹəbᵊl",  # plain English compound
    "Syringodium": "sɪɹɪŋɡˈoʊdiəm",  # seagrass genus
    "isoetifolium": "aɪsoʊˌɛtɪfˈoʊliəm",  # seagrass species
    "brahminy": "bɹˈɑːmɪni",  # BRAH-mih-nee
    "inventoried": "ˈɪnvəntˌɔːɹid",  # plain English
    "Ghufran": "ɡʊfɹˈɑːn",  # goof-RAHN
    # Kampong Lorong Buangkok post (2026-11-13) - 1.1 dry-run flags; readings proposed by Seven from standard Malay/Mandarin/name pronunciations; NOT ear-verified yet.
    "buangkok": "bwˈɑːŋkɒk",  # BWAHNG-kok - confirmed by Chris 2026-11-13
    "Sng": "sˈɜːŋ",  # SUR-ng - Chris's ruling 2026-11-13: "s as in sir, ng as in urn"
    "Teow": "tˈiːaʊ",  # TEE-ow, Teochew surname - confirmed by Chris 2026-11-13
    "Huang": "hwˈɑːŋ",  # HWAHNG
    "Yu": "jˈuː",  # YOO
    "Tu": "tˈuː",  # TOO
    "gotong": "ɡɔtˈɔːŋ",  # goh-TONG (gotong royong, mutual help)
    "royong": "ɹɔjˈɔːŋ",  # roh-YONG
    "Woodbridge": "wˈʊdbɹɪdʒ",  # WOOD-bridge, the hospital (now IMH)
    "selak": "səlˈɑːk",  # seh-LAHK (Selak Kain, "lift up your sarong")
    "Al-Firdaus": "ˌɑːlfˈɪədaʊs",  # the surau; built on the settled "Firdaus" entry above
    "Ludin": "lˈuːdɪn",  # LOO-din (Awe Bin Ludin)
    "Buang": "bwˈɑːŋ",  # BWAHNG (the old "Lorong Buang Kok" sign)
    "Kok": "kˈɒk",  # KOK
    "Intan": "ɪntˈɑːn",  # in-TAHN (Intan Azura Mokhtar)
    "Azura": "əzˈʊəɹə",  # uh-ZOO-ruh
    "Mokhtar": "mˈɒktɑːɹ",  # MOK-tar
    # Rerun 2026-11-14 - the new closing paragraph (Chris's personal note); standard Malay/name readings, NOT ear-verified yet.
    "Teliti": "təlˈiːti",  # teh-LEE-tee (Jalan Teliti)
    "Piring": "pˈɪɹɪŋ",  # PEE-ring (Tari Piring, the plate dance)
    "Sindor": "sˈɪndɔːɹ",  # SIN-dor (Jalan Sindor)
    "Yio": "jˈoʊ",  # YOH (Yio Chu Kang)
    # Lim Boon Keng post (2026-11-16) - 1.1 dry-run flags; readings proposed by Seven from standard Mandarin/name/English pronunciations; cleared by Chris's ear 2026-11-16 ("pronunciations clear").
    "Hullett": "hˈʌlɪt",  # HULL-it, the Raffles Institution principal
    "Philomathic": "fɪləmˈæθɪk",  # fil-oh-MATH-ik (Chinese Philomathic Society)
    "Historicus": "hɪstˈɔːɹɪkəs",  # his-TOR-i-kus, Lim's pen name
    "towchang": "tˈaʊtʃɑːŋ",  # TOW-chahng, the queue/plait - Hokkien-derived term; the one genuinely open reading in this set
    "Youwei": "jˈoʊweɪ",  # YOH-way (Kang Youwei)
    "Tongmenghui": "tˈoʊŋmɛŋhweɪ",  # TOHNG-meng-hway, Sun Yat-sen's Revolutionary League
    "Qu": "tʃˈuː",  # CHOO (Qu Yuan)
    "Sao": "sˈaʊ",  # SOW (the Li Sao)
    "Giles": "dʒˈaɪlz",  # JYLZ (H. A. Giles)
    "Rabindranath": "ɹəbˈɪndɹənɑːθ",  # rah-BIN-drah-nahth (Tagore)
    "Tagore": "təɡˈɔːɹ",  # tah-GOR
    "Paterson": "pˈætəɹsən",  # PAT-er-son (Paterson Hill)
    "Kon": "kˈɒn",  # KON (Stella Kon)
    "Emily": "ˈɛmɪli",  # EM-i-lee (Emily of Emerald Hill)
    "grandchildren": "ɡɹˈæntʃɪldɹən",  # plain English
    "great-grandchildren": "ɡɹˈeɪtɡɹˈæntʃɪldɹən",  # plain English
    "biculturalism": "baɪkˈʌltʃəɹəlɪzəm",  # plain English
    "civilisations": "sˌɪvɪlaɪzˈeɪʃənz",  # British -s spelling
    # Kopitiam two eggs post (2026-11-18) - 1.1 dry-run flags; standard Malay/Hokkien/name readings proposed by Seven, ear-verified by Chris 2026-11-18.
    "kaya": "kˈɑːjə",  # KAH-yah (Malay, phonetic)
    "Kaya": "kˈɑːjə",  # KAH-yah (Malay, phonetic)
    "kosong": "kˈɒsɒŋ",  # KOH-song (Malay: no sugar / empty)
    "siu": "sˈiːuː",  # SEE-oo (Hokkien: less, as in siu dai)
    "tiam": "tˈiːəm",  # TEE-am (Hokkien: shop)
    "teh": "tˈeɪ",  # TAY (Malay: tea)
    "Coffeeshop": "kˈɒfiʃɒp",  # COFFEE-shop (compound misaki cannot phonemize)
    "coffeeshop": "kˈɒfiʃɒp",  # COFFEE-shop (compound misaki cannot phonemize)
    "Foo": "fˈuː",  # FOO (Hokkien surname, the Killiney founders)
    "Tek": "tˈɛk",  # TEK (Woon Tek Seng)
    "Loi": "lˈɔɪ",  # LOY (Hokkien surname, Loi Ah Koon)
    "Kun": "kˈuːn",  # KOON (Ya Kun)
    "Johari": "dʒəʊhˈɑːri",  # jo-HAH-ree (Khir Johari)
    "serikaya": "sˌɛrɪkˈɑːjə",  # seh-ree-KAH-yah (Malay serikaya)
    "Ancel": "ˈænsəl",  # AN-sel (Ancel Keys)
    "dietitian's": "dˌaɪətˈɪʃənz",  # dietitian's, possessive (base word phonemizes; the possessive token does not)
    "Nutri-Grade": "nˈuːtɹɪˌɡɹeɪd",  # NEW-tri-grade (HPB label)
    "Nutri-Graded": "nˈuːtɹɪˌɡɹeɪdɪd",  # NEW-tri-grade-ed
    "Kasumigaseki": "kˈɑsuːmiɡɑsɛki",  # KAH-soo-mee-gah-seh-kee, two even triplets, short gah (the Tokyo building; Chris corrected the long 'gar' reading 2026-11-18) - ear-verified by Chris 2026-11-18

    "kopitiam": "kɔːpiːtjɑm",  # kor-pee-TYAM, three even beats, no stress; misaki read it as "copper team" - Chris ear catch 2026-11-18 - ear-verified by Chris 2026-11-18
    "Kopitiam": "kɔːpiːtjɑm",  # kor-pee-TYAM, three even beats, no stress; same fix
    "Kopitiam's": "kɔːpiːtjɑmz",  # kor-pee-TYAM, three even beats, no stressz; same fix
    # COE post (2026-11-19) - 1.1 dry-run flags; car-make readings proposed by Seven, NOT ear-verified yet
    "Honda": "hˈɒndə",
    "Integra": "ɪntˈɛɡrə",
    "Toyota": "tɔɪˈoʊtə",
    "Altis": "ˈæltɪs",

    # Pulau Bukom post (2026-11-19) - 1.1 dry-run flags; readings proposed by Seven, NOT ear-verified yet.
    "southwest": "sˌaʊθˈwɛst",  # plain English compound
    "Zoetwater-eiland": "zˈutvɑtərˈaɪlənd",  # Dutch 'Freshwater Island', anglicised
    "rangkek": "rˈɑŋkɛk",  # Malay, phonetic (the cone shell)
    "bukom": "bʊkˈɒm",  # boo-KOM - matches the settled 'Bukom' entry (Semakau post)
    "hukum": "hˈukum",  # Malay, phonetic ('judgement')
    "Giovanni": "dʒˌiːoʊˈvɑni",  # Italian name, English reading
    "Gaggino": "ɡɑˈdʒinoʊ",  # gah-JEE-noh, Italian name
    "Syme": "sˈaɪm",  # the agency house, rhymes with 'time'
    "Chim": "tʃˈim",  # Lee Chim Tuan, anglicised
    "rumah": "rˈumɑh",  # Malay, phonetic ('house')
    "putih": "pˈuːteɪ",  # Chris ruling 2026-11-28: "pu tay not pu tee" (ear-verified)
    "merah": "mˈɛrɑh",  # Malay, phonetic ('red')
    "Mukasan": "mukˈɑsɑn",  # Malay/Javanese name
    "Banyumas": "bɑnjˈumɑs",  # Javanese place name
    "Ular": "ˈulɑr",  # Malay, phonetic ('snake')
    "Laju": "lˈɑdʒu",  # Malay, phonetic (the ferry's name)
    "Nathan": "nˈeɪθən",  # S. R. Nathan
    "Juandi": "dʒuˈɑndi",  # Indonesian/Malay name
    "Pungot": "pˈuŋɒt",  # court-reporting spelling (Straits Times/TODAY)
    "Latif": "lɑˈtif",  # Malay/Arabic name
    "Asri": "ˈɑsri",  # Chandra Asri, Indonesian company name
    "Glencore": "ɡlˈɛnkɔːr",  # company name, GLEN-kor
    "Sudong": "sˈudɒŋ",  # Malay island name, phonetic
    "Tambakul": "tɑmbɑˈkul",  # St John's Island post, 2026-11-20; NOT ear-verified yet
    "Sekijang": "səkˈidʒɑŋ",  # St John's Island post, 2026-11-20; NOT ear-verified yet
    "Bendera": "bɛndˈɛrɑ",  # St John's Island post, 2026-11-20; NOT ear-verified yet
    "bendera": "bɛndˈɛrɑ",  # St John's Island post, 2026-11-20; NOT ear-verified yet
    "Pelepah": "pəlˈɛpɑ",  # St John's Island post, 2026-11-20; NOT ear-verified yet
    "Lazarus": "lˈæzərəs",  # St John's Island post, 2026-11-20; NOT ear-verified yet
    "Ellis": "ˈɛlɪs",  # St John's Island post, 2026-11-20; NOT ear-verified yet
    "Ellis's": "ˈɛlɪsɪz",  # St John's Island post, 2026-11-20; NOT ear-verified yet
    "Izal": "ˈaɪzəl",  # St John's Island post, 2026-11-20; NOT ear-verified yet
    "Haj": "hˈɑdʒ",  # St John's Island post, 2026-11-20; NOT ear-verified yet
    "Margaret": "mˈɑːrɡərət",  # St John's Island post, 2026-11-20; NOT ear-verified yet
    "beri-beri": "bˈɛriːbˈɛriː",  # St John's Island post, 2026-11-20; NOT ear-verified yet
    "Wembley": "wˈɛmbliː",  # St John's Island post, 2026-11-20; NOT ear-verified yet
    "Teong": "tˈiːɒŋ",  # St John's Island post, 2026-11-20; NOT ear-verified yet
    "Saravana": "sɑrɑˈvɑnɑ",  # St John's Island post, 2026-11-20; NOT ear-verified yet
    "Devan": "dɛvˈɑn",  # St John's Island post, 2026-11-20; NOT ear-verified yet
    "Coldstore": "kˈoʊldstɔːr",  # St John's Island post, 2026-11-20; NOT ear-verified yet
    "canework": "kˈeɪnwɜːrk",  # St John's Island post, 2026-11-20; NOT ear-verified yet
    "Seringat": "sərˈiŋɑt",  # St John's Island post, 2026-11-20; NOT ear-verified yet
    "seabass": "sˈiːbæs",  # St John's Island post, 2026-11-20; NOT ear-verified yet
    "Foshan": "fɒˈʃɑːn",  # Eu Tong Sen post, 2026-11-22; NOT ear-verified yet
    "Gopeng": "ɡoʊpˈɛŋ",  # Eu Tong Sen post, 2026-11-22; NOT ear-verified yet
    "Kinta": "kˈɪntə",  # Eu Tong Sen post, 2026-11-22; NOT ear-verified yet
    "Batang": "bɑtˈɑŋ",  # Eu Tong Sen post, 2026-11-22; NOT ear-verified yet
    "Wai": "wˈaɪ",  # Eu Tong Sen post, 2026-11-22; NOT ear-verified yet
    "Yien": "jˈiːn",  # Eu Tong Sen post, 2026-11-22; NOT ear-verified yet
    "Moh": "mˈɔː",  # Eu Tong Sen post, 2026-11-22; NOT ear-verified yet
    "Toi": "tˈɔɪ",  # Eu Tong Sen post, 2026-11-22; NOT ear-verified yet
    "Chang": "tʃˈɑːŋ",  # Eu Tong Sen post, 2026-11-22; NOT ear-verified yet
    "Eucliff": "jˈuːklɪf",  # Eu Tong Sen post, 2026-11-22; NOT ear-verified yet
    "Euston": "jˈuːstən",  # Eu Tong Sen post, 2026-11-22; NOT ear-verified yet
    "Sirmio": "sˈɜːmiːoʊ",  # Eu Tong Sen post, 2026-11-22; NOT ear-verified yet
    "Chee": "tʃˈiː",  # Eu Tong Sen post, 2026-11-22; NOT ear-verified yet
    "Tsuen": "tʃˈuːn",  # Eu Tong Sen post, 2026-11-22; NOT ear-verified yet
    "Shuen": "ʃˈuːn",  # Eu Tong Sen post, 2026-11-22; NOT ear-verified yet
    "Rohto": "rˈəʊtəʊ",  # Eu Tong Sen post, 2026-11-22; NOT ear-verified yet
    "Richie": "rˈɪtʃiː",  # Eu Tong Sen post, 2026-11-22; NOT ear-verified yet
    "Bak": "bˈɑːk",  # Eu Tong Sen post, 2026-11-22; NOT ear-verified yet
    "Foong": "fˈʊŋ",  # Eu Tong Sen post, 2026-11-22; NOT ear-verified yet
    "verified": "vˈɛrɪfaɪd",  # Eu Tong Sen post, 2026-11-22; NOT ear-verified yet
    "busier": "bˈɪziːər",  # Eu Tong Sen post, 2026-11-22; NOT ear-verified yet
    "Benchik": "bˈentʃik",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Boak": "bˈoːak",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Jiling": "ʤˈiːlɪŋ",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Sekak": "sˈekak",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Chawan": "tʃˈɑːwɑn",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Chawan's": "tʃˈɑːwɑnz",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "chawan": "tʃˈɑːwɑn",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Kecil": "kətʃˈiːl",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Keling": "kəlˈiːŋ",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Kubang": "kubˈɑːŋ",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Merlimau": "mərlimˈaʊ",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Merlimau's": "mərlimˈaʊz",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Mesemut": "məsəmˈuːt",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Meskol": "mˈeskɒl",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Pesek": "pəsˈek",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Pesek's": "pəsˈeks",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Sakra": "sˈɑːkrə",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Sakra's": "sˈɑːkrəz",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Sambulan": "sambulˈɑn",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Samulun": "samulˈun",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Seburus": "səburˈus",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Semulun": "səmulˈun",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Sinbolan": "sinbolˈɑn",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Terumbu": "tərˈumbuː",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Nenak": "nˈenak",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Hamzah": "hˈɑːmzə",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Haughton": "hˈɔːtən",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "seraya": "səɹˈɑːjə",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "kajang": "kˈɑːʤɑŋ",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "pau": "pˈaʊ",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "mengesek": "məŋˈesek",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "biola": "biˈəʊlə",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "kera": "kˈerə",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "A*STAR": "eɪstˈɑːɹ",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "DuPont": "dupˈɒnt",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Sembcorp": "sˈemkɔːp",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Sumitomo": "sumitˈəʊməʊ",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Tumbok": "tumbˈɒk",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Opih": "ˈɒpɪh",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Limau": "limˈaʊ",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Xifan": "ʃiːfˈɑn",  # Jurong Island post, 2026-11-24; NOT ear-verified yet
    "Jubin": "dʒˈuːbɪn",  # Pulau Ubin post, 2026-11-25; NOT ear-verified yet
    "jubin": "dʒˈuːbɪn",  # Pulau Ubin post, 2026-11-25; NOT ear-verified yet
    "Chioh-sua": "tʃˈiːɒk sˈuːɑː",  # Pulau Ubin post, 2026-11-25; NOT ear-verified yet
    "Balai": "bˈɑːlaɪ",  # Pulau Ubin post, 2026-11-25; NOT ear-verified yet
    "Kekek": "kˈɛkɛk",  # Pulau Ubin post, 2026-11-25; NOT ear-verified yet
    "Ketam": "kətˈɑːm",  # Pulau Ubin post, 2026-11-25; NOT ear-verified yet
    "Petai": "pətˈaɪ",  # Pulau Ubin post, 2026-11-25; NOT ear-verified yet
    "Aik": "ˈaɪk",  # Pulau Ubin post, 2026-11-25; NOT ear-verified yet
    "Heslop": "hˈɛslɒp",  # Pulau Ubin post, 2026-11-25; NOT ear-verified yet
    "Endut": "ˈɛndʊt",  # Pulau Ubin post, 2026-11-25; NOT ear-verified yet
    "Endun": "ˈɛndʊn",  # Pulau Ubin post, 2026-11-25; NOT ear-verified yet
    "Senin": "sənˈiːn",  # Pulau Ubin post, 2026-11-25; NOT ear-verified yet
    "Noordin": "nˈɔːdɪn",  # Pulau Ubin post, 2026-11-25; NOT ear-verified yet
    "Fo": "fˈɔː",  # Pulau Ubin post, 2026-11-25; NOT ear-verified yet
    "Kassim": "kˈɑːsɪm",  # Pulau Ubin post, 2026-11-25; NOT ear-verified yet
    "Ang": "ˈɑːŋ",  # Pulau Ubin post, 2026-11-25; NOT ear-verified yet
    "Kui": "kwˈiː",  # Pulau Ubin post, 2026-11-25; NOT ear-verified yet
    "Brandt": "brˈænt",  # Pulau Ubin post, 2026-11-25; NOT ear-verified yet
    "Heiligtum": "hˈaɪlɪktʊm",  # Pulau Ubin post, 2026-11-25; NOT ear-verified yet,
    "Hng": "hˈəŋ",
    "Melkøya": "mˈɛlkɔɪə",
    "Kitimat": "kˈɪtɪmæt",
    "regasification": "riːɡˈæsɪfɪkˈeɪʃən",
    "regasified": "riːɡˈæsɪfaɪd",
    "regasifies": "riːɡˈæsɪfaɪz",
    "Iswaran": "ˈɪswərən",
    "Samsung": "sˈæmsʌŋ",
    "Qatargas": "kˈɑːtɑːɡæs",
    "Slal": "slˈɑːl",
    "Kari": "kˈɑːriː",
    "Elin": "ˈɛlɪn",
    "FueLNG": "fjˈuːəl ˈɛl ˈɛn dʒˈiː",
    "Bellina": "bˈɛliːnə",
    "Hanwha": "hˈɑːnwɑː",
    "Mackenzie": "məkˈɛnziː",
    "Preece": "prˈiːs",
    "Cardew": "kˈɑːdjuː",
    "Gordon": "ɡˈɔːdən",
    "Cheong": "tʃˈiːɒŋ",
    "replanned": "riːplˈænd",
    "Dennon": "dˈɛnən",
    "Mandopop": "mˈændəʊpɒp",
    "Mobil's": "mˈəʊbɪlz",
    "Zaki": "zˈɑːkiː",
    "Yamani": "jəˈmɑːniː",
    "declassified": "diːklˈæsɪfaɪd",
    "Ngiam": "nˈjɑːm",
    "Amoco": "əmˈəʊkəʊ",
    "Aramco": "ərˈæmkəʊ",
    "Exxon": "ˈɛksɒn",
    "majeure": "mɑːʒˈɜː",
    "Reagan": "rˈeɪɡən",
    "Reagan's": "rˈeɪɡənz",
    "refuelled": "riːfjˈuːəld",
    "Vivian": "vˈɪviːən",
    "Balakrishnan": "bˌɑːləkrˈɪʃnən",
    "dimmed": "dˈɪmd",
    "airconditioning": "eəkəndˈɪʃənɪŋ",
    "gunmen": "ɡˈʌnmɛn",
    # Haw Par Villa (2026-11-27)
    "Kwang": "kwˈɑːŋ",
    "Sakyamuni": "ʃɑːkjəmˈuːniː",
    "Kwek": "kwˈɛk",
    "Sua": "sˈuːɑː",
    "Hua": "hwˈɑː",
    "Liu": "lˈjuː",
    "Qinguang": "tʃˈɪŋɡwˈɑːŋ",
    "conmen": "kˈɒnmɛn",
    "Ltd": "lˈɪmɪtɪd",
    "Ror": "rˈɔː",
    "Woh": "wˈəʊ",
    "Ethel": "ˈɛθəl",
    "Mulvany": "mʌlvˈeɪniː",
    "Leonard": "lˈɛnəd",
    "Sime": "sˈiːm",
    "Sumida": "sˈuːmɪdɑː",
    "Haruzo": "hˈɑːruːzoʊ",
    "retried": "riːtrˈaɪd",
    "Siew": "sˈiːuː",
    "Puthucheary": "pˈuːθʊtʃɪəriː",
    "Zahari": "zɑːhˈɑːriː",
    "POW": "pˈaʊ",
    "angsana": "ɑːŋsˈɑːnə",
    "Macartney's": "məkˈɑːtniz",
    "Julien": "dʒˈuːliːən",
    "Cahn's": "kˈɑːnz",
    "Garfield": "ɡˈɑːfiːld",
    "Woolner's": "wˈʊlnəz",
    "Yamoto": "jˈɑːmətoʊ",
    "Syonan-ko": "ʃˈoʊnɑːnkoʊ",
    "Tonan": "tˈoʊnɑːn",
    "tearoom": "tˈiːruːm",
    "Tojo": "tˈoʊdʒoʊ",
    "Hideki": "hˈɪdekiː",
    "Seishiro": "sˈeɪʃɪroʊ",
    "Itagaki": "ɪtɑːɡˈɑːkiː",
    "Terauchi": "tˈɛrɑːuːtʃiː",
    "XI": "ɪlˈɛvən",
    "kacang": "kˈɑːtʃɑːŋ",
    "Kacang": "kˈɑːtʃɑːŋ",
    "kachang": "kˈɑːtʃɑːŋ",
    "puteh": "pˈuːteɪ",  # Chris ruling 2026-11-28: "pu tay not pu tee" (ear-verified)
    "kuda": "kˈuːdɑː",
    "murukku": "mˈʊrʊkuː",
    "nasi": "nˈɑːsiː",
    "lemak": "lˈɛmɑːk",
    "rojak": "rˈoʊdʒɑːk",
    "pasar": "pˈɑːsɑːr",
    "tuckshop": "tˈʌkʃɒp",
    "tagline": "tˈæɡlaɪn",
    "standalone": "stˈændəloʊn",
    "titbits": "tˈɪtbɪts",
    "multiplied": "mˈʌltɪplaɪd",
    "Thanjavur": "tˈɑːndʒəvʊər",
    "Nadu": "nˈɑːduː",
    "Nagappan": "nˈɑːɡɑːpɑːn",
    "Arumugam": "ɑːrˈuːmʊɡəm",
    "Amirthaalangaaram": "əmɪrθɑːlɑːŋɡˈɑːrəm",
    "Moorthy": "mˈʊrtiː",
    "Moorthy's": "mˈʊrtiːz",
    "Vasantha": "vəsˈɑːnθə",
    "anemonefish": "əˈnɛməniːfɪʃ",
    "logged": "lˈɒɡd",
    "Jong": "dʒˈɒŋ",
    "Salu": "sˈɑːluː",
    # The Three Worlds (2026-11-29)
    "ronggeng": "rˈɒŋɡɛŋ",
    "Petain": "pətˈɑːn",
    "Bajiao": "bˈɑːdʒiːaʊ",
    "Wutai": "wˈuːtaɪ",
    "Lau": "lˈaʊ",
    "joget": "dʒˈɒɡɛt",
    "Samad": "səmˈɑːd",
    "Lantai": "lˈɑːntaɪ",
    "getai": "ɡˈətaɪ",
    "Terang": "tərˈɑːŋ",
    "Bulan": "bˈuːlɑːn",
    "Thunderface": "θˈʌndərfeɪs",
    "Frankie": "frˈæŋkiː",
    "Yung": "jˈʊŋ",
    "Yuen": "jˈuːən",
    "Taylor": "tˈeɪlər",
    "Kuok": "kwˈɒk",
    "Datoh": "dˈɑːtoʊ",
    "Segai": "sˈɛɡaɪ",
    "Ovaltine": "ˈoʊvəltiːn",
    "shijie": "ʃˈiːdʒɛ",
    "Xin": "ʃˈiːn",
    "Fanhua": "fˈɑːnhwɑː",
    "sekijang": "səkˈidʒɑŋ",
    "pelepah": "pəlˈɛpɑ",
    "Cikgu": "tʃˈiːkɡuː",
    "Jalil": "dʒəlˈiːl",
    "Jaafar": "dʒˈɑːfɑːr",
    "Minggu": "mˈiːŋɡuː",
    "waterbiking": "wˈɔːtərbaɪkɪŋ",
    "lampu": "lˈɑːmpuː",
    "ang": "ˈɑŋ",
    "teng": "tˈɛŋ",
    "beh": "bˈɛː",
    "tau": "tˈaʊ",
    "Laurie": "lˈɔːriː",
    "Johnston": "dʒˈɒnstən",
    "Chulalongkorn": "tʃʊlˈɑːlɔːŋkɔːn",
    "koleh": "kˈoːlɛ",
    "Png": "pˈɜːŋ",
    "dives": "dˈaɪvz",
    "Dromgold": "drˈɒmɡoʊld",
    "Neo-Palladian": "nˈiːoʊpəlˈeɪdiːən",
    "Hancock": "hˈæŋkɒk",
    "theatrette": "θˈiːətrˈɛt",
    "assemblymen": "əsˈɛmblimˈɛn",
    "Jeyaretnam": "dʒˈeɪərˈɛtnəm",
    "Jeyaretnam's": "dʒˈeɪərˈɛtnəmz",
    "Mirza": "mˈɪərzə",
    "Shirazee": "ʃɪrˈɑːziː",
    "Rio": "rˈiːoʊ",
    "Rita": "rˈiːtə",
    "Tivoli": "tˈɪvəliː",
    "Marcus": "mˈɑːrkəs",
    "Kartar": "kˈɑːrtɑːr",
    "Chao": "tʃˈaʊ",
    "Sa": "sˈɑː",
    "Kurt": "kˈɜːrt",
    "Russell": "rˈʌsəl",
    "Chesham": "tʃˈɛʃəm",
    "Meier": "mˈaɪər",
    "Kempinski": "kɛmpˈɪnskiː",
    "folktales": "fˈoʊkteɪlz",
    "katak": "kˈɑːtɑk",
    "kodok": "kˈodok",
    "Kodok": "kˈodok",
    "Sekodok": "səkˈodok",
    "Gajah": "ɡˈɑːdʒɑː",
    "Jejawi": "dʒədʒˈɑːwiː",
    "Fairchild": "fˈeərtʃaɪld",
    "Hewlett-Packard": "hjˈuːlɪtpˈækɑːrd",
    "STMicroelectronics": "ˈɛs tˈiː mˌaɪkroʊɪlɛktrˈɒnɪks",
    "Redhill": "rˈɛdhɪl",
    "Setron's": "sˈɛtrɒnz",
    "Seagate": "sˈiːɡeɪt",
    "Rollei": "rˈɒlaɪ",
    "Rolleiflex": "rˈɒlɪflɛks",
    "Kio": "kˈiːoʊ",
    "Toshiba": "təʃˈiːbə",
    "Soitec": "sˈɔɪtɛk",
    "Siltronic": "sɪltrˈɒnɪk",
    "Infineon": "ɪnfˈɪniːɒn",
    "cleanrooms": "klˈiːnruːmz",
    "TI": "tˈiː ˈaɪ",
    "Satumu": "sɑːtˈuːmuː",
    "Nan'an": "nɑːnˈɑːn",
    "Loh": "lˈɔː",
    "Beihong": "bˈeɪhˈɒŋ",
    "Chuang": "tʃwˈɑːŋ",
    "Neo": "nˈiːoʊ",
    "Khadakvasla": "kədˈɑːkvˈɑːslə",
    "Gustavus": "ɡʌstˈɑːvəs",
    "Pangkor": "pˈɑːŋkɔː",
    "Segari": "səɡˈɑːriː",
    "Lumut": "lˈuːmʊt",
    "Tapah": "tˈɑːpɑː",
    "Blantan": "blˈɑːntɑːn",
    "Loewen": "lˈəʊən",
    "Satumu's": "sɑːtˈuːmuːz",
    "Bennett": "bˈɛnɪt",
    "lightkeeper": "lˈaɪtkiːpər",
    "sa": "sɑː",
    "satu": "sˈɑːtuː",
    "tumu": "tˈuːmuː",
    "Bruguiera": "bruːɡˈɪərə",
    "Setamu": "sətˈɑːmuː",
    "Setumu": "sətˈuːmuː",
    "Situmbu": "sɪtˈuːmbuː",
    'vidyadhari': 'vɪdjɑːðˈɑːriː',
    'Minchin': 'mˈɪntʃɪn',
    'Simons': 'sˈaɪmənz',
    'Che': 'tʃˈɛ',
    'Puan': 'pˈuːən',
    'Zubaidah': 'zuːbˈaɪdɑː',
    'Mariam': 'mɑːrˈiːɑːm',
    'Mildmay': 'mˈaɪldmeɪ',
    "Conrad's": 'kˈɒnrædz',
    'Duncan': 'dˈʌŋkən',
    'Woodleigh': 'wˈʊdliː',
}

# Abbreviated titles that misaki can't pronounce (falls back to "?", same
# failure mode as PRONUNCIATION_OVERRIDES above) - fixed by expanding the
# text itself before synthesis instead of a phoneme override, since a
# phoneme override still leaves the abbreviation's period as a literal
# mid-sentence pause token (tested: "Fr." -> phoneme override still
# produced an audible full-stop pause right after the word; text expansion
# to "Father" avoids the period entirely). Deliberately NOT pre-expanding
# every entry in ABBREVIATIONS above - several are ambiguous out of context
# ("St." = Saint or Street, "No." = Number or the word "no") and would risk
# a wrong expansion sounding worse than the original gap. Add an entry here
# only once actually heard mispronounced in a real render, matching
# PRONUNCIATION_OVERRIDES's policy above. Mirror new entries into
# docs/pronunciation-fixes.md too - see the note above that dict.
def _ordinal_suffix(n: int) -> str:
    """"st"/"nd"/"rd"/"th" for a day-of-month number (11-13 are always
    "th", including 11, 12, 13 - not just 11 - since "-teen" numbers don't
    follow the last-digit pattern the way 21, 22, 23... do)."""
    if 11 <= (n % 100) <= 13:
        return "th"
    return {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")


ABBREVIATION_EXPANSIONS = {
    # Force Z clock times (2026-11-02 dry-run flags): misaki cannot
    # phonemize "HH:MM" and would spell the digits. 12-hour narrative
    # register, matching the post's own "two o'clock" style.
    re.compile(r"\b11:13\b"): "eleven thirteen",
    re.compile(r"\b12:33\b"): "twelve thirty-three",
    re.compile(r"\b13:18\b"): "one eighteen",
    re.compile(r"\bFr\.(?=\s)"): "Father",
    # "Pte Ltd" / "Pte. Ltd." - misaki has no entry for either token and
    # spells both out. Always "Private Limited" in prose. Caught on the
    # Malaysian railway-land post ("M+S Pte Ltd").
    re.compile(r"\bPte\.?\s+Ltd\.?"): "Private Limited",
    # Standalone "Ltd." (no preceding "Pte") - same "?" failure as above.
    # "Co. Ltd." -> "Co. Limited"; "Co." itself already phonemizes fine.
    # Caught on the Lim Peng Siang post ("Ho Hong Steamship Co. Ltd.").
    re.compile(r"\bLtd\.(?=[\s,.]|$)"): "Limited",
    # "vs." - misaki drops the abbreviation as a literal "?" ("Say vs.
    # What" -> "Say <unknown> What"). Always reads as "versus" in prose
    # (sport, law, comparisons alike), so a general expansion is safe.
    # Caught in the ageism-gap post's own title.
    re.compile(r"\bvs\.(?=\s|$)"): "versus",
    # Editorial square brackets inside a quotation - "including [to]
    # immediate family members", "[sic]", "[the Ministry] said". misaki
    # reads the "[" and "]" as literal "?" tokens. Strip the brackets,
    # keep the word(s). Only matches a bracketed run of letters/spaces,
    # so a "[...]" ellipsis is left untouched. Caught on the SkillsFuture
    # post ("including [to] immediate family members").
    re.compile(r"\[([A-Za-z][A-Za-z ]*)\]"): r"\1",
    # The CV noun "resume"/"resumes" -> the accented "résumé"/"résumés",
    # which PRONUNCIATION_OVERRIDES then reads as "REH-zoo-may". This is
    # done as a text rewrite, not a phoneme override, so it can be
    # context-aware: misaki's bare "resume" entry is the VERB ("the trial
    # will resume", "operations resumed") and must stay untouched.
    # Singular "resume" is only rewritten when a determiner / possessive /
    # attributive adjective precedes it (the noun context); the whitelist
    # has gaps, but a missed noun just keeps the verb reading - the safe
    # direction. Plural "resumes" is taken as the noun by default (the
    # 3rd-person-singular verb "resumes" is rare; handle per-post if it
    # ever appears). Caught by Chris on the ageism-gap post.
    re.compile(r"\b(a|an|the|her|his|my|your|their|our|its|one|another|each|every|that|this|these|those|hers|old|new|updated|fresh|blank|polished|first|second|two-page|one-page)\s+resume\b"):
        lambda m: f"{m.group(1)} résumé",
    re.compile(r"\bresumes\b"): "résumés",
    # "S$" (Singapore dollar notation) - misaki produces a literal "?"
    # token for the "$" right after "S" ("S$50 million" -> "S <unknown>
    # fifty million"). Tried "SGD" as a fix first, but it spells out as
    # individual letters ("S, G, D") rather than saying "Sing Dollar" -
    # confirmed by testing directly against misaki.en.G2P. Reordering to
    # "<amount> <million/billion/thousand> Singapore dollars" (moving the
    # unit word after the amount, dropping the "S$" prefix, appending the
    # full phrase at the end) phonemizes correctly and reads naturally.
    # Plain "$" (used elsewhere for prices, e.g. "$2.70") is untouched -
    # this only matches the "S$" prefix specifically. The amount pattern
    # requires proper thousands grouping (\d+(?:,\d{3})*) rather than a
    # loose [\d,]* so it can't swallow a *trailing* comma - "S$1,000, and
    # plainclothes officers" was becoming "1,000, Singapore dollars and
    # plainclothes" (comma misplaced), caught on the fine-city post.
    # "US$" must be handled first: the S$ rule below used to match the "S$"
    # inside "US$42 billion", reading it as "U 42 billion Singapore dollars"
    # (caught on the 1914 bank-run post). The S$ and M$ rules now also
    # require a non-letter before them.
    re.compile(r"\bUS\$(\d+(?:,\d{3})*(?:\.\d+)?)(\s+(?:million|billion|thousand))?"): r"\1\2 US dollars",
    re.compile(r"(?<![A-Za-z])S\$(\d+(?:,\d{3})*(?:\.\d+)?)(\s+(?:million|billion|thousand))?"): r"\1\2 Singapore dollars",
    # "M$" - the Malayan dollar (the pre-1967 currency; officially the
    # Malaya and British Borneo dollar, but universally shortened to
    # "Malayan dollar"). Same failure mode as S$ ("M" + a literal "?" for
    # the "$"), same fix. Caught on the Christmas Island post ("M$20
    # million", "M$1.5 million", "M$48 million").
    re.compile(r"(?<![A-Za-z])M\$(\d+(?:,\d{3})*(?:\.\d+)?)(\s+(?:million|billion|thousand))?"): r"\1\2 Malayan dollars",
    # "HK$" - the Hong Kong dollar, same "?" failure and same fix. Caught on
    # the Lien Ying Chow post ("savings of HK$10").
    re.compile(r"(?<![A-Za-z])HK\$(\d+(?:,\d{3})*(?:\.\d+)?)(\s+(?:million|billion|thousand))?"): r"\1\2 Hong Kong dollars",
    # "DD Month" dates (the house style throughout post prose, e.g. "25
    # August 1963") - misaki reads the bare day numeral as a cardinal
    # ("twenty-five August"), but spoken English always reads the day-of-
    # month as an ordinal regardless of how it's written ("the twenty-fifth
    # of August"); the year stays cardinal ("nineteen sixty-three"), which
    # is why only the day gets touched here, not the whole date. Confirmed
    # by testing directly against misaki.en.G2P: appending the correct
    # ordinal suffix and restoring "the ... of" both phonemize correctly,
    # including misaki's own "a"/"an"-style linking of "the" to "ði" before
    # a vowel (e.g. "the 18th of February" -> "ði ˌAtˈiːnθ"). This is a
    # third, distinct root cause from the two in PRONUNCIATION_OVERRIDES's
    # dict comment above: not an unknown word, not a wrong lexicon entry,
    # but a correct entry read under the wrong number-reading convention -
    # misaki can't tell from a bare numeral alone whether it's a cardinal
    # or ordinal context. Matched as a function (not a static string) since
    # the correct suffix depends on the day's value.
    re.compile(r"\b(\d{1,2}) (January|February|March|April|May|June|July|August|September|October|November|December)\b"):
        lambda m: f"the {m.group(1)}{_ordinal_suffix(int(m.group(1)))} of {m.group(2)}",
    # "King Edward VII" (the college of medicine named after him) - misaki
    # applies its letter-spelling fallback to the Roman numeral after the
    # name ("V, I, I") instead of the ordinal a regnal number is actually
    # read as ("the Seventh"). This is the "letter-spelling fallback
    # applied to the wrong token" root cause (see the comment above
    # KNOWN_LETTER_SPELLED / scan_for_letter_spelled_words() further down
    # this file) - fixed as a literal phrase match here instead of a
    # general Roman-numeral pattern, since a Roman numeral after a name
    # is genuinely context-dependent: "World War II" is read as "World
    # War Two" (cardinal), not "World War the Second" (ordinal), so a
    # blanket regnal-number rule would get other cases wrong. Add another
    # literal entry here if a different regnal number is ever caught
    # mispronounced, rather than generalizing early.
    re.compile(r"\bKing Edward VII\b"): "King Edward the Seventh",
    # "King George VI" / "Elizabeth II" (the Elizabeth Choy post) - same
    # root cause and fix pattern as "King Edward VII" above.
    re.compile(r"\bKing George VI\b"): "King George the Sixth",
    re.compile(r"\bElizabeth II\b"): "Elizabeth the Second",
    # "Edward VIII" (Clifford Pier post) - same regnal-number root
    # cause and literal-phrase fix as "King Edward VII" above.
    re.compile(r"\bEdward VIII\b"): "Edward the Eighth",
    # "Shock Therapy II" (the 1979 wage policy's own nickname, as used on
    # the Lim Chong Yah post) - same root cause as "King Edward VII"
    # above, but the *other* reading direction: a Roman numeral after a
    # program/sequel name is read as a cardinal ("World War Two"), not an
    # ordinal, unlike a person's regnal number. Caught by
    # scan_for_letter_spelled_words(), not scan_for_unknown_tokens() -
    # misaki reads "II" as fluent, confident letters ("I, I"), it just
    # doesn't know that's wrong here.
    re.compile(r"\bShock Therapy II\b"): "Shock Therapy Two",
    # "Zubir Said" - the composer's surname is /saˈiːd/ ("sah-EED"), but
    # misaki reads the bare word "Said" as the English past tense
    # ("sed"). Can't safely override "Said" in the phoneme dict (it would
    # break "he said" in ordinary prose), so rewrite the full name to
    # "Zubir Saeed", which PRONUNCIATION_OVERRIDES then voices correctly.
    # National-symbols post.
    re.compile(r"\bZubir Said\b"): "Zubir Saeed",
    # "St" (no period) before a capitalised name - always "Saint" in this
    # blog's prose ("the Brothers of St Gabriel", "St Louis Marie Grignion
    # de Montfort"), never "Street" (which is always spelled out in full,
    # or written "St." with the period). misaki has no entry for bare "St"
    # and spells it "S, T". Scoped to "St" + whitespace + a Capitalised
    # word so it can't touch "21st"/"1st" (no word boundary there anyway)
    # or a sentence-final "St." Caught on the Jalan Payoh Lai / Kangkar
    # post; kept as a narrow pattern rather than expanding the ambiguous
    # "St." per the policy note above ABBREVIATION_EXPANSIONS.
    re.compile(r"\bSt(?=\s+[A-Z][a-z])"): "Saint",
    # A four-digit year range written with an en-dash or hyphen
    # ("2020-2021", "1997-2025") - misaki drops the dash as an audible
    # "?" and mushes the two years together ("twenty twenty? twenty
    # twenty one"). Spoken as "<year> to <year>", each year read as the
    # usual cardinal. Text substitution rather than a phoneme override
    # since the dash sits between two separate tokens. First hit: the
    # "2020-2021 collapse" on the travel-bug post.
    re.compile(r"\b(\d{4,})[–-](\d{4})\b"): r"\1 to \2",
    # The abbreviated-second-year form of a year range ("1941-42",
    # "2020-21") - misaki drops the dash and mangles the join the same
    # way as the full form above. Expand the second year from the first
    # two digits of the first: "1941-42" -> "1941 to 1942". Must sit
    # after the \d{4}-\d{4} rule (that one has already consumed the full
    # form). National-symbols... no, the JSP post ("the 1941-42
    # campaign").
    re.compile(r"\b(\d{2})(\d{2})[–-](\d{2})\b"): r"\g<1>\g<2> to \g<1>\g<3>",
    # "puay kee chu" (Tiong Bahru/SIT post) - "puay kee" is one word
    # (Hokkien for "airplane"), "chu" a separate word ("house"), a 2+1
    # grouping that three plain space-separated tokens don't convey (see
    # the "puay-kee" PRONUNCIATION_OVERRIDES entry above). Text rewrite
    # rather than a phoneme override alone, since the fix is joining two
    # tokens into one, not just picking a phoneme for either.
    re.compile(r"\bpuay kee\b"): "puay-kee",
    # "mei ren wo" - same 2+1 grouping problem, same fix (see the
    # "mei-ren" PRONUNCIATION_OVERRIDES entry above).
    re.compile(r"\bmei ren\b"): "mei-ren",
    # "Lau Pa Sat" (shoreline post) - fused for the "Lau-Pa-Sat" override,
    # so ordinary "sat"/"Pa" elsewhere stay untouched.
    re.compile(r"\bLau Pa Sat\b"): "Lau-Pa-Sat",
    # "Lim Boon Keng" - fused so the name reads as one even word, not three
    # stressed ones (see the "Lim-Boon-Keng" PRONUNCIATION_OVERRIDES entry).
    re.compile(r"\bLim Boon Keng\b"): "Lim-Boon-Keng",
    re.compile(r"\bGoh Geok Yian\b"): "Goh-Geok-Yian",
    # Roman-numeral regnal number (Eredia post): "Shah III" read as "Shah the Third".
    re.compile(r"\bShah III\b"): "Shah the Third",
    re.compile(r"\bShah II\b"): "Shah the Second",
    re.compile(r"\bOei Tiong Ham\b"): "Oei-Tiong-Ham",
    re.compile(r"\bEu Tong Sen\b"): "Eu-Tong-Sen",
    re.compile(r"\bLee Kong Chian\b"): "Lee-Kong-Chian",
    re.compile(r"\bLim Nee Soon\b"): "Lim-Nee-Soon",
    re.compile(r"\bTan Ean Kiam\b"): "Tan-Ean-Kiam",
    re.compile(r"\bLee Choon Guan\b"): "Lee-Choon-Guan",
    re.compile(r"\bLim Peng Siang\b"): "Lim-Peng-Siang",
    re.compile(r"\bHo Ah Yam\b"): "Ho-Ah-Yam",
    re.compile(r"\bWong Ah Fook\b"): "Wong-Ah-Fook",
    re.compile(r"\bLow Peng Yam\b"): "Low-Peng-Yam",
    re.compile(r"\bSeow Poh Leng\b"): "Seow-Poh-Leng",
    # Barings' account number, read digit by digit as traders said it.
    re.compile(r"\b88888\b"): "eight eight eight eight eight",
    re.compile(r"\bThio Chan Bee\b"): "Thio-Chan-Bee",
    re.compile(r"\bLim Yew Hock\b"): "Lim-Yew-Hock",
    re.compile(r"\bTan Eng Joo\b"): "Tan-Eng-Joo",
    re.compile(r"\bWee Cho Yaw\b"): "Wee-Cho-Yaw",
    re.compile(r"\bOng Piah Teng\b"): "Ong-Piah-Teng",
    re.compile(r"\bLim Beng Quan\b"): "Lim-Beng-Quan",
    re.compile(r"\bChua Keh Hai\b"): "Chua-Keh-Hai",
    re.compile(r"\bAw Boon Haw\b"): "Aw-Boon-Haw",
    re.compile(r"\bWee Kheng Chiang\b"): "Wee-Kheng-Chiang",
    re.compile(r"\bWee Ee Cheong\b"): "Wee-Ee-Cheong",
    re.compile(r"\bLien Ying Chow\b"): "Lien-Ying-Chow",
    re.compile(r"\bTan Koh Siang\b"): "Tan-Koh-Siang",
    re.compile(r"\bLee Thor Seng\b"): "Lee-Thor-Seng",
    re.compile(r"\bChoo Poh Keng\b"): "Choo-Poh-Keng",
    re.compile(r"\bTang See Chim\b"): "Tang-See-Chim",
    re.compile(r"\bchap ji kee\b"): "chap-ji-kee",
    re.compile(r"\bLee Keng Yan\b"): "Lee-Keng-Yan",
    re.compile(r"\bTan Keong Saik\b"): "Tan-Keong-Saik",
    re.compile(r"\bTan Sia Kuang\b"): "Tan-Sia-Kuang",
    re.compile(r"\bTan Lark Sye\b"): "Tan-Lark-Sye",
    re.compile(r"\bLoke Wan Tho\b"): "Loke-Wan-Tho",
    re.compile(r"\bTay Woo Seng\b"): "Tay-Woo-Seng",
    re.compile(r"\bHow Wan Hong\b"): "How-Wan-Hong",
    re.compile(r"\bChi Owyang\b"): "Chi-Owyang",
    re.compile(r"\bNanyang Siang Pau\b"): "Nanyang-Siang-Pau",
    re.compile(r"\bTan Kah Kee\b"): "Tan-Kah-Kee",
    re.compile(r"\bSun Yat Sen\b"): "Sun-Yat-Sen",
    re.compile(r"\bLim Chu Kang\b"): "Lim-Chu-Kang",
    re.compile(r"\bLi Yuemei\b"): "Li-Yuemei",
    re.compile(r"\bHua Mulan\b"): "Hua-Mulan",
    re.compile(r"\bChoah Ah Lam\b"): "Choah-Ah-Lam",
    re.compile(r"\bTan Yeok Seong\b"): "Tan-Yeok-Seong",
    re.compile(r"\bTan Ean Teck\b"): "Tan-Ean-Teck",
    re.compile(r"\bWan Leong Gay\b"): "Wan-Leong-Gay",
    re.compile(r"\bHuang Qiuhong\b"): "Huang-Qiuhong",
    re.compile(r"\bPo Leung Kok\b"): "Po-Leung-Kok",
    re.compile(r"\bPo Leung Kuk\b"): "Po-Leung-Kuk",
    re.compile(r"\bSeah Eu Chin\b"): "Seah-Eu-Chin",
    re.compile(r"\bHoo Ah Kay\b"): "Hoo-Ah-Kay",
    re.compile(r"\bTan Jiak Kim\b"): "Tan-Jiak-Kim",
    re.compile(r"\bOng Kong Chang\b"): "Ong-Kong-Chang",
    re.compile(r"\bOng Kong Teng\b"): "Ong-Kong-Teng",
    re.compile(r"\bLim Ah Tye\b"): "Lim-Ah-Tye",
    re.compile(r"\bKoh Seow Chuan\b"): "Koh-Seow-Chuan",
    re.compile(r"\bZhang Huimei\b"): "Zhang-Huimei",
    re.compile(r"\bTan Tock Seng\b"): "Tan-Tock-Seng",
    re.compile(r"\bCheang Hong Lim\b"): "Cheang-Hong-Lim",
    re.compile(r"\bYong Nyuk Lin\b"): "Yong-Nyuk-Lin",
    re.compile(r"\bYa'acob\b"): "Yaacob",
    re.compile(r"\bChoa Kim Keat\b"): "Choa-Kim-Keat",
    re.compile(r"\bChia Thye Poh\b"): "Chia-Thye-Poh",
    re.compile(r"\bKim Jong Un\b"): "Kim-Jong-Un",
    re.compile(r"\bTua Pek Kong\b"): "Tua-Pek-Kong",
    re.compile(r"\bLim Kim San\b"): "Lim-Kim-San",
    re.compile(r"\bGoh Keng Swee\b"): "Goh-Keng-Swee",
    re.compile(r"\bLim Choon Huat\b"): "Lim-Choon-Huat",
    re.compile(r"\bTan Siew Sin\b"): "Tan-Siew-Sin",
    re.compile(r"\bPang Gek Kim\b"): "Pang-Gek-Kim",
    re.compile(r"\bLee Kuan Yew\b"): "Lee-Kuan-Yew",
    re.compile(r"\bSeet Seng Huat\b"): "Seet-Seng-Huat",
    re.compile(r"\bHoo Tiang Lai\b"): "Hoo-Tiang-Lai",
    re.compile(r"\bTwa Pek Kong\b"): "Tua-Pek-Kong",
    re.compile(r"\bOng Ewe Hai\b"): "Ong-Ewe-Hai",
    re.compile(r"\bOng Tiang Swee\b"): "Ong-Tiang-Swee",
    re.compile(r"\bOng Siew Eng\b"): "Ong-Siew-Eng",
    re.compile(r"\bLim Eng Moh\b"): "Lim-Eng-Moh",
    re.compile(r"\bChee Swee Cheng\b"): "Chee-Swee-Cheng",
    re.compile(r"\bChoy Khun Heng\b"): "Choy-Khun-Heng",
    re.compile(r"\bCathay Keris\b"): "Cathay-Keris",
}


def _apply_abbreviation_expansions(text: str) -> str:
    for pattern, replacement in ABBREVIATION_EXPANSIONS.items():
        text = pattern.sub(replacement, text)
    return text


# The fused names above ("Wee Kheng Chiang" -> "Wee-Kheng-Chiang") exist only
# to steer the voice, but the fused form is what lands in timing.json, so
# anything shown to a viewer (the .srt, burned-in Short captions, the Watch
# widget) passes through caption_text() to put the spaces back. Only exact
# fusions are reversed - a rule whose pattern is the plain name and whose
# replacement is that name hyphenated - so real compounds like
# "Build-To-Order" are left alone.
_UNFUSE = {
    repl: repl.replace("-", " ")
    for pattern, repl in ABBREVIATION_EXPANSIONS.items()
    if isinstance(repl, str) and "-" in repl and pattern.pattern == r"\b" + repl.replace("-", " ") + r"\b"
}


def caption_text(text: str) -> str:
    for fused, plain in _UNFUSE.items():
        text = text.replace(fused, plain)
    return text


def _process_block(block: str, narrative: list[str]) -> bool:
    """Returns False if this block signals the Sources divider (stop)."""
    if block == "---":
        return False
    if block.startswith("!["):
        return True  # image
    if HEADING_RE.match(block):
        return True  # section heading - reader navigation, not narrated
    if BACK_LINK_RE.match(block):
        return True
    if ITALIC_CAPTION_RE.match(block) and not block.startswith("**"):
        return True  # image caption

    cleaned = GALLERY_LINK_RE.sub("", block)
    cleaned = MD_LINK_RE.sub(r"\1", cleaned)
    cleaned = BOLD_RE.sub(r"\1", cleaned)
    cleaned = EMPHASIS_RE.sub(r"\1", cleaned)
    cleaned = _apply_abbreviation_expansions(cleaned)
    cleaned = cleaned.strip()
    if cleaned:
        narrative.append(cleaned)
    return True


def extract_narrative(markdown_text: str) -> list[str]:
    # Drop front matter
    parts = markdown_text.split("---", 2)
    if markdown_text.startswith("---") and len(parts) >= 3:
        front_matter, body = parts[1], parts[2]
    else:
        front_matter, body = "", markdown_text

    title_match = re.search(r'^title:\s*"?(.+?)"?\s*$', front_matter, re.MULTILINE)
    title = title_match.group(1) if title_match else ""
    # The title bypasses _process_block(), so apply the same abbreviation
    # expansions here - otherwise a "vs." / "Fr." / date in a post's title
    # gets spelled out letter-by-letter in the narration (the ageism-gap
    # title, "... Say vs. What They Do").
    title = _apply_abbreviation_expansions(title).strip()

    narrative = [title] if title else []
    buf: list[str] = []
    html_depth = 0

    def flush() -> bool:
        """Flush buffered prose lines as one block. Returns False to stop."""
        text = "\n".join(buf).strip()
        buf.clear()
        if not text:
            return True
        return _process_block(text, narrative)

    for line in body.strip("\n").split("\n"):
        if html_depth > 0:
            # A standalone "//" comment line inside a <script> block can
            # legitimately mention a tag name in prose (e.g. "the Listen
            # widget's <audio> element" - a real comment generated by
            # build_watch_widget.py) without it being real markup. Skip tag
            # scanning for those lines specifically, rather than any line
            # containing "//" - a URL like "https://..." also contains "//"
            # but never at the start of a line, so this doesn't risk
            # swallowing real tag-count changes elsewhere in the script.
            if not line.strip().startswith("//"):
                for m in HTML_TAG_RE.finditer(line):
                    html_depth += -1 if m.group(1) else 1
                html_depth = max(html_depth, 0)
            continue

        if line.strip().startswith("<"):
            if not flush():
                return narrative
            for m in HTML_TAG_RE.finditer(line):
                html_depth += -1 if m.group(1) else 1
            html_depth = max(html_depth, 0)
            continue

        if line.strip() == "":
            if not flush():
                return narrative
            continue

        buf.append(line)

    flush()
    return narrative


# Sentence splitting for per-sentence synthesis (needed for real timing -
# see module docstring). General-purpose sentence tokenizers (spaCy's
# default sentencizer, NLTK's Punkt) were both tested against this blog's
# actual text and got real cases wrong (e.g. splitting "Fr. Ambroise
# Maistre" into two sentences at "Fr."), so this uses a small deterministic
# abbreviation whitelist instead - a period only ends a sentence if the
# word before it isn't a known abbreviation AND the text after it starts
# with an uppercase letter or a quote. Extend ABBREVIATIONS if a new post's
# text hits another false split.
ABBREVIATIONS = {
    "fr", "mr", "mrs", "ms", "dr", "st", "rev", "prof", "sgt", "capt", "lt", "gen", "col",
    "ave", "blvd", "rd", "no", "vs", "etc", "jr", "sr", "inc", "ltd", "co",
}


def split_sentences(text: str) -> list[str]:
    sentences = []
    start = 0
    for m in re.finditer(r"[.!?]+[\"')\]]*(?=\s|$)", text):
        end = m.end()
        after = text[end:end + 2].lstrip()
        if after and not (after[0].isupper() or after[0] in "\"'"):
            continue
        before = text[:m.start()]
        word_match = re.search(r"(\w+)$", before)
        word = word_match.group(1).lower() if word_match else ""
        # A lone letter before the period ("J.", "P.") is an initial, not a
        # sentence end - matters most for back-to-back initials ("J. P.
        # Bastiani"), where without this each initial got synthesized as
        # its own Kokoro sentence, producing an audible stutter/pause at
        # every initial instead of one flowing name. Caught on the
        # pineapple-kings post.
        if word in ABBREVIATIONS or len(word) == 1:
            continue
        sentences.append(text[start:end].strip())
        start = end
    tail = text[start:].strip()
    if tail:
        sentences.append(tail)
    return sentences


SAMPLE_RATE = 24000

# Per-sentence audio cache. Synthesis (the Kokoro forward pass) is the
# slow step; on a re-run after a pronunciation-override tweak almost every
# sentence is byte-for-byte the same as last time, so we key each
# sentence's audio on its exact text + voice + accent + the pronunciation
# overrides that actually touch it, and reload the .npy instead of
# re-synthesizing. Per-machine, gitignored, safe to delete.
_CACHE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".narration-cache")


def _lang_code_for(voice: str) -> str:
    # Kokoro's lang_code selects the espeak-ng phonemization backend and
    # must match the voice's accent, not just be a fixed default - an
    # American lang_code on a British voice (bf_*/bm_*) mispronounces
    # accent-dependent phonemes. Voice prefixes: af/am=American,
    # bf/bm=British (the only two accents this project has used so far).
    return "b" if voice.startswith(("bf_", "bm_")) else "a"


def lexicon_overrides(overrides=None) -> dict:
    """PRONUNCIATION_OVERRIDES plus a capitalised copy of every lowercase
    entry. misaki keeps separate gold entries for some capitalised words, so
    a lowercase fix alone misses a title-case or sentence-initial use - the
    graves-to-gardens title read "Graves" as "grahv" though "graves" was
    fixed. An explicit capitalised entry always wins over the copy."""
    overrides = PRONUNCIATION_OVERRIDES if overrides is None else overrides
    out = dict(overrides)
    for k, v in overrides.items():
        if k.islower():
            out.setdefault(k[0].upper() + k[1:], v)
    return out


def _active_db(a) -> float:
    """Active level of a clip (dBFS): mean power of the 50 ms frames within
    35 dB of its loudest frame, so pauses inside a sentence don't count."""
    import numpy as np
    w = SAMPLE_RATE // 20
    k = len(a) // w
    if k == 0:
        return float(10 * np.log10(np.mean(np.square(a, dtype=np.float64)) + 1e-20))
    p = np.mean(np.square(a[: k * w].astype(np.float64)).reshape(k, w), axis=1)
    return float(10 * np.log10(p[p > p.max() * 10 ** -3.5].mean() + 1e-20))


def _sentence_cache_key(sent: str, voice: str, lang_code: str) -> str:
    # Only the overrides whose word appears in this sentence can change its
    # audio, so a change to an unrelated override doesn't bust the cache.
    lo = sent.lower()
    relevant = sorted((k, v) for k, v in PRONUNCIATION_OVERRIDES.items() if k.lower() in lo)
    payload = json.dumps({"s": sent, "v": voice, "l": lang_code, "o": relevant},
                         ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:32]


def _build_pipeline(lang_code: str):
    # The Kokoro model is already cached on disk; silence huggingface_hub's
    # per-load "unauthenticated requests to the HF Hub" notice (it fires
    # once per worker process otherwise, just noise for a cached model).
    os.environ.setdefault("HF_HUB_VERBOSITY", "error")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        from kokoro import KPipeline
        pipeline = KPipeline(lang_code=lang_code)
        pipeline.g2p.lexicon.golds.update(lexicon_overrides())
    return pipeline


def _synth_one(pipeline, sent: str, voice: str):
    import numpy as np
    import torch
    seg_parts = []
    with torch.inference_mode():
        for result in pipeline(sent, voice=voice, split_pattern=None):
            if result.audio is not None:
                a = result.audio
                seg_parts.append(a.numpy() if hasattr(a, "numpy") else a)
    if not seg_parts:
        return None
    return np.concatenate(seg_parts).astype(np.float32)


# --- parallel synthesis workers (spawn; one KPipeline per worker) --------
# Sentences are independent, so they synthesize in parallel. Kokoro's
# audio is already nondeterministic run to run (a stochastic step in the
# decoder, no seed) - two plain serial runs of the same text differ by a
# small, inaudible amount - so --jobs does not make the audio any less
# reproducible than it already was. The sample count per sentence, and so
# timing.json and the .srt, is stable regardless of --jobs. The cache is
# what freezes a specific render for exact re-runs.
_W = {}


def _worker_init(voice: str, lang_code: str, jobs: int, use_cache: bool):
    import torch
    torch.set_num_threads(max(1, (os.cpu_count() or 2) // jobs))
    _W["pipeline"] = _build_pipeline(lang_code)
    _W["voice"] = voice
    _W["lang_code"] = lang_code
    _W["use_cache"] = use_cache


def _worker_synth(item):
    import numpy as np
    sent, voice = item if isinstance(item, tuple) else (item, _W["voice"])
    key = _sentence_cache_key(sent, voice, _W["lang_code"])
    path = os.path.join(_CACHE_DIR, key + ".npy")
    if _W["use_cache"] and os.path.exists(path):
        return np.load(path), True
    audio = _synth_one(_W["pipeline"], sent, voice)
    if audio is not None and _W["use_cache"]:
        os.makedirs(_CACHE_DIR, exist_ok=True)
        np.save(path, audio)
    return audio, False


# --- voice clone (option A of docs/superpowers/specs/2026-10-10-voice-clone-design.md)
# Kokoro speaks every sentence exactly as before (same overrides, same
# George cache entries), then OpenVoice's tone-colour converter re-voices it
# towards Chris's reference recording. The converter runs in its own
# environment (.venv-openvoice) via scripts/openvoice_convert.py. It keeps
# the clip length to within a few ms; each converted sentence is padded or
# trimmed to George's exact sample count, so timing.json, the .srt and the
# avatar's mouth shapes (which check George's cache, see
# avatar_visemes.cache_provenance) are unchanged.
_ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DEFAULT_CLONE_REF = os.path.join(_ROOT, "scratch", "voice", "ref-full.wav")
CLONE_MAX_DRIFT_S = 0.040  # one video frame at 25 fps


def _openvoice_python() -> str:
    sub = "Scripts/python.exe" if os.name == "nt" else "bin/python"
    return os.path.join(_ROOT, ".venv-openvoice", sub)


def _file_sha256(path: str) -> str:
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def _clone_cache_key(george_key: str, ref_sha: str) -> str:
    # A new reference recording busts every clone entry; George's own
    # entries (keyed without this) stay valid.
    payload = json.dumps({"k": george_key, "c": "openvoice", "r": ref_sha}, sort_keys=True)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:32]


def _match_length(audio, n: int, sent: str):
    """Pad with silence or trim to n samples; stop if the drift is over a frame."""
    import numpy as np
    drift = (len(audio) - n) / SAMPLE_RATE
    if abs(drift) > CLONE_MAX_DRIFT_S:
        raise SystemExit(f"--clone: converted sentence is {drift * 1000:+.0f} ms off George's "
                         f"length (limit {CLONE_MAX_DRIFT_S * 1000:.0f} ms): {sent}")
    if len(audio) >= n:
        return audio[:n].astype(np.float32)
    return np.concatenate([audio, np.zeros(n - len(audio), dtype=np.float32)]).astype(np.float32)


def clone_openvoice(sentences: list[str], george: list, george_paths: list[str],
                    ref: str, use_cache: bool = True, run=None) -> list:
    """George's per-sentence audio -> the same sentences re-voiced, each the
    same length. Cached in .narration-cache/ beside the George entries."""
    import subprocess
    import tempfile
    import numpy as np
    import soundfile as sf

    if not os.path.exists(ref):
        raise SystemExit(f"--clone: reference recording not found: {ref}")
    py = _openvoice_python()
    ref_sha = _file_sha256(ref)
    out: list = [None] * len(sentences)
    paths = [os.path.join(_CACHE_DIR, _clone_cache_key(os.path.basename(p)[:-4], ref_sha) + ".npy")
             for p in george_paths]
    miss = []
    for i, a in enumerate(george):
        if a is None:
            continue
        if use_cache and os.path.exists(paths[i]):
            out[i] = np.load(paths[i])
        else:
            miss.append(i)
    print(f"Voice clone (OpenVoice): {len(miss)} to convert, "
          f"{sum(a is not None for a in out)} from cache", file=sys.stderr)
    if not miss:
        return out
    if run is None and not os.path.exists(py):
        raise SystemExit(f"--clone openvoice: {py} not found; set up .venv-openvoice "
                         "(see the voice-clone spec, bake-off setup notes)")
    os.makedirs(_CACHE_DIR, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        jobs = []
        for i in miss:
            src, dst = os.path.join(tmp, f"{i:04d}-in.wav"), os.path.join(tmp, f"{i:04d}-out.wav")
            sf.write(src, george[i], SAMPLE_RATE)
            jobs.append({"in": src, "out": dst})
        clips = os.path.join(tmp, "src-clips")
        os.makedirs(clips)
        # George's embedding is made once (then cached); seed it from the
        # 24 longest sentences of this narration.
        longest = sorted((i for i, a in enumerate(george) if a is not None),
                         key=lambda i: -len(george[i]))[:24]
        for i in longest:
            sf.write(os.path.join(clips, f"{i:04d}.wav"), george[i], SAMPLE_RATE)
        manifest = os.path.join(tmp, "jobs.json")
        with open(manifest, "w", encoding="utf-8") as f:
            json.dump(jobs, f)
        cmd = [py, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "openvoice_convert.py"),
               "--ref", ref, "--manifest", manifest, "--se-dir", _CACHE_DIR, "--src-clips", clips]
        (run or subprocess.run)(cmd, check=True)
        for i, job in zip(miss, jobs):
            a, sr = sf.read(job["out"], dtype="float32")
            if sr != SAMPLE_RATE:
                raise SystemExit(f"--clone: converter wrote {sr} Hz, expected {SAMPLE_RATE}")
            out[i] = _match_length(a, len(george[i]), sentences[i])
            if use_cache:
                np.save(paths[i], out[i])
    return out


def synthesize_with_timing(paragraphs: list[str], voice: str, out_path: str,
                           jobs: int = 1, use_cache: bool = True,
                           clone: str | None = None, clone_ref: str = DEFAULT_CLONE_REF,
                           speakers: dict | None = None, cast: dict | None = None,
                           script: list | None = None, pauses: dict | None = None,
                           level_cap: float = 0.0, wav_copy: bool = False) -> list[dict]:
    """Synthesize each sentence separately (see split_sentences() above),
    concatenating the audio and recording each sentence's exact real
    duration as its timing - free, no separate alignment step. Writes
    <out_path>.timing.json (list of {text, offset_s, duration_s}) and
    <out_path>.srt alongside the audio. Returns the sentence list.

    jobs > 1 fans the per-sentence synthesis out to a process pool;
    use_cache reloads unchanged sentences from .narration-cache/ instead
    of re-synthesizing them. Prints a dot per sentence so a long run
    visibly progresses.

    speakers/cast (multi-voice): speakers maps sentence index (0-based,
    as str or int) -> speaker tag, cast maps tag -> Kokoro voice, optionally
    "voice@dB" for a gain trim applied to that tag's sentences at assembly
    (after the cache, so trimming never re-synthesises or changes timing;
    Kokoro voices differ in loudness - am_fenrir ~+4.5 dB on am_michael). Every
    sentence must be tagged and every tag cast, or this stops - a
    mis-split sentence list would otherwise shift every voice. All cast
    voices must share one accent (one KPipeline). Without speakers every
    sentence uses `voice`, exactly as before.

    script (performance script): a list of {index, speaker, text} that
    replaces the split text sentence for sentence and supplies the speaker
    tags. An empty text is a zero-duration placeholder - no audio, a timing
    entry of duration 0 at the running offset, no subtitle cue - so every
    index keeps its place for cue sheets and scene ranges keyed by index."""
    import numpy as np
    import soundfile as sf

    lang_code = _lang_code_for(voice)
    if script is not None:
        entries = sorted(script, key=lambda e: int(e["index"]))
        if [int(e["index"]) for e in entries] != list(range(len(entries))):
            raise SystemExit("performance script indices must run 0..n-1 without gaps")
        sentences = [e["text"].strip() for e in entries]
        speakers = {int(e["index"]): e["speaker"] for e in entries}
    else:
        sentences = [s for para in paragraphs for s in split_sentences(para) if s]
    n = len(sentences)
    if speakers is not None:
        tags = {int(k): v for k, v in speakers.items()}
        if sorted(tags) != list(range(n)):
            raise SystemExit(f"speakers file tags {len(tags)} sentences (indices "
                             f"{min(tags)}..{max(tags)}); the text splits into {n}")
        uncast = sorted({t for t in tags.values() if t not in (cast or {})})
        if uncast:
            raise SystemExit(f"speaker tag(s) {uncast} have no voice in the cast map")
        spk = [tags[i] for i in range(n)]
        voices = [cast[t].split("@", 1)[0] for t in spk]
        gains = [float(cast[t].split("@", 1)[1]) if "@" in cast[t] else 0.0 for t in spk]
        if len({_lang_code_for(v) for v in voices}) != 1:
            raise SystemExit("cast mixes accents (am/af vs bm/bf); not supported")
        lang_code = _lang_code_for(voices[0])
    else:
        spk, voices, gains = [None] * n, [voice] * n, [0.0] * n
    print(f"Synthesizing {n} sentence(s)"
          + (f" across {jobs} workers" if jobs > 1 else "")
          + ("" if use_cache else ", cache disabled") + " ...", file=sys.stderr)

    seg_audios: list = [None] * n
    paths = [os.path.join(_CACHE_DIR, _sentence_cache_key(s, v, lang_code) + ".npy")
             for s, v in zip(sentences, voices)]
    done = 0

    def _tick() -> None:
        nonlocal done
        done += 1
        sys.stderr.write(".")
        if done % 50 == 0 or done == n:
            sys.stderr.write(f" {done}/{n}\n")
        sys.stderr.flush()

    # Pass 1: everything already in the cache, no model load needed.
    miss = []
    for i, sent in enumerate(sentences):
        if not sent:                      # performance-script placeholder: zero duration
            seg_audios[i] = np.zeros(0, dtype=np.float32)
            _tick()
        elif use_cache and os.path.exists(paths[i]):
            seg_audios[i] = np.load(paths[i])
            _tick()
        else:
            miss.append(i)
    hits = n - len(miss)

    # Pass 2: synthesize the rest - serially for a handful, else in a pool
    # sized to the work (no point spawning 4 workers for 2 sentences).
    if miss:
        pool_jobs = min(jobs, len(miss))
        if pool_jobs <= 1:
            pipeline = _build_pipeline(lang_code)
            for i in miss:
                audio = _synth_one(pipeline, sentences[i], voices[i])
                seg_audios[i] = audio
                if audio is not None and use_cache:
                    os.makedirs(_CACHE_DIR, exist_ok=True)
                    np.save(paths[i], audio)
                _tick()
        else:
            ctx = multiprocessing.get_context("spawn")
            with ctx.Pool(pool_jobs, initializer=_worker_init,
                          initargs=(voice, lang_code, pool_jobs, use_cache)) as pool:
                for i, (audio, _cached) in zip(
                        miss, pool.imap(_worker_synth, [(sentences[j], voices[j]) for j in miss], chunksize=1)):
                    seg_audios[i] = audio
                    _tick()

    if clone == "openvoice":
        seg_audios = clone_openvoice(sentences, seg_audios, paths, clone_ref, use_cache=use_cache)

    # Per-sentence levelling (opt-in): each sentence's active level is trimmed
    # toward its voice's median, the correction capped at +/-level_cap dB.
    # Measured on the raw cached audio, before the per-tag gain.
    lvl = [_active_db(a) if a is not None and len(a) else None for a in seg_audios]
    trims = [0.0] * n
    if level_cap:
        for v in set(voices):
            vals = [lvl[i] for i in range(n) if voices[i] == v and lvl[i] is not None]
            if not vals:
                continue
            med = float(np.median(vals))
            for i in range(n):
                if voices[i] == v and lvl[i] is not None:
                    trims[i] = round(max(-level_cap, min(level_cap, med - lvl[i])), 2)

    # Pauses (opt-in): head silence, then a gap before every sentence after the
    # first: breaks[index] if given, else sentence_gap_s. A zero-duration
    # placeholder takes no gap of its own; its gap carries to the next spoken
    # sentence (the larger wins), and its offset is that sentence's start.
    pz = pauses or {}
    head = int(round(float(pz.get("head_s", 0.0)) * SAMPLE_RATE))
    sgap = float(pz.get("sentence_gap_s", 0.0))
    breaks = {int(k): float(v) for k, v in (pz.get("breaks") or {}).items()}
    all_audio = [np.zeros(head, dtype=np.float32)] if head else []
    sentences_out: list[dict] = []
    cursor = head                      # samples; offsets are exact sample positions
    carry, placed_any, waiting = 0.0, False, []
    for i, (sent, seg_audio, sv, st, g) in enumerate(zip(sentences, seg_audios, voices, spk, gains)):
        if seg_audio is None:
            continue
        gap_s = breaks.get(i, sgap) if i > 0 else 0.0
        if not len(seg_audio):         # placeholder
            carry = max(carry, gap_s)
        else:
            gap_s = max(gap_s, carry) if placed_any else 0.0
            carry = 0.0
            gap = int(round(gap_s * SAMPLE_RATE))
            if gap:
                all_audio.append(np.zeros(gap, dtype=np.float32))
                cursor += gap
            total_db = g + trims[i]
            if total_db:
                seg_audio = (seg_audio * 10 ** (total_db / 20)).astype(np.float32)
            placed_any = True
        entry = {
            "text": sent,
            "offset_s": round(cursor / SAMPLE_RATE, 4),
            "duration_s": round(len(seg_audio) / SAMPLE_RATE, 4),
        }
        if pauses is not None and len(seg_audio) and i > 0:
            entry["gap_before_s"] = round(gap / SAMPLE_RATE, 4)
        if speakers is not None:
            entry["speaker"], entry["voice"] = st, sv
            if g:
                entry["gain_db"] = g
        if level_cap and lvl[i] is not None:
            entry["level_db"], entry["level_trim_db"] = round(lvl[i], 2), trims[i]
        sentences_out.append(entry)
        if len(seg_audio):
            all_audio.append(seg_audio)
            cursor += len(seg_audio)
            for e in waiting:          # placeholders sit at the next spoken sentence's start
                e["offset_s"] = entry["offset_s"]
            waiting = []
        else:
            waiting.append(entry)

    if use_cache:
        print(f"  {n - hits} synthesized, {hits} from cache", file=sys.stderr)

    full_audio = np.concatenate(all_audio) if all_audio else np.zeros(0, dtype=np.float32)
    sf.write(out_path, full_audio, SAMPLE_RATE)
    if wav_copy:   # lossless copy, sample-identical timing, for a downstream master
        sf.write(os.path.splitext(out_path)[0] + ".wav", full_audio, SAMPLE_RATE, subtype="FLOAT")

    base = os.path.splitext(out_path)[0]
    with open(f"{base}.timing.json", "w", encoding="utf-8") as f:
        json.dump(sentences_out, f, indent=2, ensure_ascii=False)
    # utf-8-sig (BOM) + CRLF: the em-dashes and curly quotes in the
    # narration are non-ASCII, and a BOM-less .srt gets misread as
    # Windows-1252 by Subtitle Edit / Notepad / some upload parsers
    # (em-dash shows as "â€""). The BOM forces UTF-8 detection.
    with open(f"{base}.srt", "w", encoding="utf-8-sig", newline="\r\n") as f:
        f.write(_build_srt(sentences_out))

    return sentences_out


def _srt_timestamp(t: float) -> str:
    total_ms = max(0, round(t * 1000))
    h, rem = divmod(total_ms, 3_600_000)
    m, rem = divmod(rem, 60_000)
    s, ms = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


# .srt is now for YouTube's caption track, not the burned-in video (which
# no longer has one) or the Watch widget (which chunks timing.json itself
# in JS). So build it to ordinary subtitle conventions rather than
# one-whole-sentence-per-cue: <=2 lines of <=~42 chars, <=~6s per cue,
# a small gap between cues, and word-boundary splits only.
SRT_MAX_LINE = 42
SRT_TARGET_CUE_CHARS = 68   # aim ~2 lines of 34
SRT_TARGET_CUE_SEC = 5.5
SRT_GAP_SEC = 0.08          # ~2 frames at 25fps - keeps cues from touching
SRT_MIN_START = 0.08        # don't start the first cue at exactly 0.000
_CLAUSE_END = (",", ";", ":", "—")


def _wrap_srt_lines(text: str) -> str:
    """Wrap to at most two lines, choosing the space split that makes the
    longer line as short as possible; one line if it already fits."""
    if len(text) <= SRT_MAX_LINE or " " not in text:
        return text
    spaces = [i for i, c in enumerate(text) if c == " "]
    best = min(spaces, key=lambda i: max(i, len(text) - i - 1))
    return text[:best] + "\n" + text[best + 1:]


def _segment_sentence(text: str, start: float, dur: float) -> list[tuple[float, float, str]]:
    """One narration sentence -> a list of (cue_start, cue_end, cue_text).
    Splits the words into N roughly-equal groups (N chosen so each group
    is about SRT_TARGET_CUE_CHARS / SRT_TARGET_CUE_SEC), nudging every cut
    to a nearby clause boundary so cues break at natural pauses and no
    cue flashes a stray word. Time is shared out by character count."""
    words = text.split()
    if not words:
        return []
    n = max(1,
            -(-len(text) // SRT_TARGET_CUE_CHARS),
            -(-int(dur * 10) // int(SRT_TARGET_CUE_SEC * 10)))
    n = min(n, len(words))

    # cumulative char position after each word (with the joining space)
    cum, acc = [], 0
    for w in words:
        acc += len(w) + 1
        cum.append(acc)
    total_chars = cum[-1]

    cut_after: list[int] = []          # word indices to cut *after*
    for k in range(1, n):
        target = total_chars * k / n
        wi = min(range(len(words) - 1), key=lambda i: abs(cum[i] - target))
        for cand in sorted(range(max(0, wi - 2), min(len(words) - 1, wi + 3)),
                           key=lambda i: abs(i - wi)):
            if words[cand].endswith(_CLAUSE_END):
                wi = cand
                break
        while wi in cut_after and wi < len(words) - 2:
            wi += 1
        cut_after.append(wi)

    pieces, prev = [], 0
    for wi in sorted(set(cut_after)):
        pieces.append(" ".join(words[prev:wi + 1]))
        prev = wi + 1
    pieces.append(" ".join(words[prev:]))

    grand = sum(len(p) for p in pieces) or 1
    cues: list[tuple[float, float, str]] = []
    t = start
    for j, p in enumerate(pieces):
        share = dur * (len(p) / grand)
        cue_start = max(t, SRT_MIN_START)
        cue_end = start + dur if j == len(pieces) - 1 else t + share - SRT_GAP_SEC
        cues.append((cue_start, max(cue_end, cue_start + 0.3), p))
        t += share
    return cues


def _build_srt(sentences: list[dict]) -> str:
    cues: list[tuple[float, float, str]] = []
    for s in sentences:
        if not s["text"].strip() or s["duration_s"] <= 0:   # zero-duration placeholder: no cue
            continue
        cues.extend(_segment_sentence(caption_text(s["text"]), s["offset_s"], s["duration_s"]))
    blocks = [
        f"{i}\n{_srt_timestamp(cs)} --> {_srt_timestamp(ce)}\n{_wrap_srt_lines(txt)}\n"
        for i, (cs, ce, txt) in enumerate(cues, 1)
    ]
    return "\n".join(blocks)


def scan_for_unknown_tokens(narrative: list[str], voice: str) -> list[tuple[str, list[str]]]:
    """Run the extracted narrative through misaki's G2P directly - text
    only, no audio synthesis, so this is nearly instant - and flag every
    sentence where it produces its own "unknown word/symbol" marker (a
    literal U+2753 "?" character in the phoneme output). This is the
    "unknown word or symbol" bug category from docs/pronunciation-fixes.md
    (e.g. "Ng", "Fr.", "S$" before each was fixed) - misaki has no
    lexicon entry at all for the word/symbol and falls back to spelling
    it out letter by letter, which is a real, programmatically detectable
    signal, unlike the *other* bug category (a confidently wrong existing
    entry, e.g. "stung"/"graves") where misaki's output looks like
    ordinary fluent phonemes with nothing to scan for - that category can
    only be caught by ear, this function does not attempt it.

    Returns (sentence, [unknown words]) pairs, not just the flagged
    sentence - pinpointing the exact word(s) matters, since a long
    sentence with several rare proper nouns makes "the problem is
    somewhere in here" nearly useless in practice (a real case: the
    Benjamin Sheares post flagged two ~50-word sentences with no
    indication of which word in each was the actual culprit, until
    checked by hand). Found per-token, not by re-searching the
    whole-sentence string for "?": an unknown word/proper-noun token gets
    `phonemes=None` from misaki (checked first), while an unknown symbol
    embedded inside a larger token (e.g. "S$50" tokenizes as one token
    whose `phonemes` is "?s fifty", not None) still carries a literal "?"
    inside that token's own phonemes string - both cases are checked here
    since neither alone covers both.

    Applies PRONUNCIATION_OVERRIDES first so a word already fixed there
    (e.g. "Ng") doesn't get flagged again on every future post that
    happens to use it - this mirrors exactly what synthesize_with_timing()
    does before the real synthesis run, so the scan reflects what will
    actually be produced. ABBREVIATION_EXPANSIONS is already reflected in
    `narrative`, since extract_narrative() applies it during extraction,
    before this function ever sees the text.
    """
    from misaki import en

    lang_code = "b" if voice.startswith(("bf_", "bm_")) else "a"
    g2p = en.G2P(british=(lang_code == "b"))
    g2p.lexicon.golds.update(lexicon_overrides())

    flagged = []
    for para in narrative:
        for sent in split_sentences(para):
            if not sent:
                continue
            _, toks = g2p(sent)
            unknown_words = [
                tok.text for tok in toks
                if tok.phonemes is None or "❓" in tok.phonemes
            ]
            if unknown_words:
                flagged.append((sent, unknown_words))
    return flagged


# Initialisms confirmed, by ear, to genuinely be read as individual
# letters in real speech ("H-D-B", not a blended word) - not a guess from
# the text pattern alone, since misaki can't tell "HDB" (correct as
# letters) from "II" or "VII" (wrong - should be a number word) purely by
# looking at the token; both get the identical letter-by-letter treatment
# internally. Seeded 2026-08-27 from a survey of every post's actual
# narration text; grows reactively like the two dicts above - add an
# entry here only once Chris has confirmed it's actually meant to be
# spelled out, never speculatively. Anything letter-spelled that's NOT in
# this set gets flagged by scan_for_letter_spelled_words() below for
# review, the same way scan_for_unknown_tokens() flags a word/symbol
# misaki has no lexicon entry for at all - a different root cause, same
# "catch it before it ships instead of by ear" idea.
KNOWN_LETTER_SPELLED = {
    "NLB",
    "BDC",
    "BBC", "BMT", "CBD", "CC", "CEO", "CHIJ", "CMG", "CMPB", "CPF", "CS", "DBS", "DFI", "DMV",
    "EDB", "FMSR", "FX", "GDP", "GPO", "HDB", "HSBC", "IPPT", "KLM", "KNILM", "KTM", "LED", "MP", "MRT",
    "NS", "NTUC", "NUS", "NWC", "OCBC", "OUB", "OUE", "POSB", "PTSD", "SCDF", "SG", "UK", "UN",
    "UOB", "UOL", "US", "USS", "SPH", "HMS", "ING", "UBS", "MUFG", "PGP", "SS", "PKMS", "PAP", "OBE", "MND", "JTC",
    "LNG", "SP", "YTL", "PGN", "SKK", "PUB", "MB", "LDL", "BMJ",
    "COE",
    "ERP",
    "NCS",
    "SGX",
    "NMN",
    "BP", "SPC", "SRC", "IHI",
    "RKO",
    "MGM",
    "HP",
    "SGS",
    "IBM",
    "TSMC",
    "SSMC",
    "NXP",
    "UMC",
    "VSMC",
    "OKH", "EDP", "BG", "SLNG", "PNG", "FSRU", "SBS", }

_letter_phoneme_cache: dict[str, str] = {}


def _letter_phoneme(letter: str, g2p) -> str:
    """The phoneme misaki itself produces for a single letter name (e.g.
    "V" -> "vˈiː"), stress marks and whitespace stripped - the building
    block scan_for_letter_spelled_words() compares a token's actual
    phonemes against, to tell "read as its own letters spelled out"
    apart from "read as a word". Cached since every letter gets looked up
    repeatedly across a post's many multi-letter tokens."""
    if letter not in _letter_phoneme_cache:
        ps, _ = g2p(letter)
        _letter_phoneme_cache[letter] = re.sub(r"[ˈˌ\s]", "", ps)
    return _letter_phoneme_cache[letter]


def scan_for_letter_spelled_words(narrative: list[str], voice: str) -> list[tuple[str, list[str]]]:
    """Flags every ALL-CAPS token misaki reads by spelling out its own
    letters ("VII" -> "V, I, I") that isn't on the KNOWN_LETTER_SPELLED
    allowlist above - a different, broader root cause than
    scan_for_unknown_tokens(): that function catches a word/symbol
    misaki has *no* lexicon entry for at all (phonemes=None or an
    embedded "?"); this one catches a token misaki *can* phonemize,
    confidently and correctly by its own internal rule for short
    all-caps tokens, but where that rule is simply the wrong one for
    this particular token (a Roman numeral after a name, or a genuine
    acronym Singaporeans actually say as a blended word rather than
    spelling out - "MINDEF", not "M-I-N-D-E-F").

    Detected by comparison, not by guessing from capitalization alone:
    build the phoneme string spelling the token's own letters out one by
    one (via _letter_phoneme(), itself derived from misaki's own output
    for each letter - not a hand-typed table) and check whether the
    token's *actual* phonemes match that reconstruction. A token read as
    a real word instead (e.g. "NASA", "COVID") won't match and is left
    alone.

    Every match gets checked against KNOWN_LETTER_SPELLED - a token on
    that list (confirmed by ear to be genuinely correct as spelled
    letters) is not flagged; anything else is, exactly like
    scan_for_unknown_tokens()'s output. This is *not* a fully automated
    check the way the unknown-word scan is - misaki cannot know that
    "HDB" is correct as letters while "II" (in "Shock Therapy II") is
    not, since both get identical treatment internally; a human has to
    make that call once per new token, then it goes on the allowlist.
    """
    from misaki import en

    lang_code = "b" if voice.startswith(("bf_", "bm_")) else "a"
    g2p = en.G2P(british=(lang_code == "b"))
    g2p.lexicon.golds.update(lexicon_overrides())

    flagged = []
    for para in narrative:
        for sent in split_sentences(para):
            if not sent:
                continue
            _, toks = g2p(sent)
            hits = []
            for tok in toks:
                if tok.phonemes is None or len(tok.text) < 2:
                    continue
                if not tok.text.isalpha() or not tok.text.isupper():
                    continue
                if tok.text in KNOWN_LETTER_SPELLED:
                    continue
                guess = "".join(_letter_phoneme(c, g2p) for c in tok.text)
                actual = re.sub(r"[ˈˌ\s]", "", tok.phonemes)
                if actual == guess:
                    hits.append(tok.text)
            if hits:
                flagged.append((sent, hits))
    return flagged


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("post_path")
    parser.add_argument("out_path")
    parser.add_argument("--voice", default="bm_george")
    parser.add_argument("--dry-run", action="store_true", help="print extracted text only")
    parser.add_argument("--jobs", type=int,
                        default=min(4, max(1, (os.cpu_count() or 2) - 2)),
                        help="parallel sentence-synthesis workers (default: CPU count - 2, "
                             "capped at 4; 1 = bit-exact serial)")
    parser.add_argument("--no-cache", action="store_true",
                        help="ignore .narration-cache/ and re-synthesize every sentence")
    parser.add_argument("--clone", choices=["openvoice"], default=None,
                        help="re-voice the Kokoro narration towards Chris's recording "
                             "(off by default; needs .venv-openvoice)")
    parser.add_argument("--clone-ref", default=DEFAULT_CLONE_REF,
                        help="reference recording for --clone (default: scratch/voice/ref-full.wav)")
    parser.add_argument("--speakers", default=None,
                        help="multi-voice: JSON file mapping sentence index (0-based) -> speaker tag")
    parser.add_argument("--script", default=None,
                        help="multi-voice performance script: JSON list of {index, speaker, text}; "
                             "replaces the post's sentences (empty text = zero-duration placeholder)")
    parser.add_argument("--pauses", default=None,
                        help="JSON {head_s, sentence_gap_s, breaks: {index: gap_s}}: silence inserted at "
                             "assembly (gap before each sentence); timing.json reflects it exactly")
    parser.add_argument("--level-sentences", type=float, default=0.0, metavar="CAP_DB",
                        help="trim each sentence toward its voice's median active level, capped at +/-CAP_DB")
    parser.add_argument("--wav-copy", action="store_true",
                        help="also write <out>.wav (32-bit float, same samples) for lossless mastering")
    parser.add_argument("--cast", default=None,
                        help="multi-voice: TAG=voice[@dB][,...] for the tags in --speakers (@dB = gain trim); "
                             "--voice remains the narrator recorded in .voice.json")
    args = parser.parse_args()
    speakers = cast = script = pauses = None
    if args.pauses:
        with open(args.pauses, "r", encoding="utf-8") as f:
            pauses = json.load(f)
    if args.script:
        with open(args.script, "r", encoding="utf-8") as f:
            script = json.load(f)
        if args.speakers:
            raise SystemExit("--script carries its own speaker tags; drop --speakers")
        cast = dict(kv.split("=", 1) for kv in (args.cast or "").split(",") if kv)
        speakers = {}       # filled from the script inside synthesize_with_timing
        if args.clone:
            raise SystemExit("--script with --clone is not supported")
    if args.speakers:
        with open(args.speakers, "r", encoding="utf-8") as f:
            speakers = json.load(f)
        cast = dict(kv.split("=", 1) for kv in (args.cast or "").split(",") if kv)
        if args.clone:
            raise SystemExit("--speakers with --clone is not supported")

    with open(args.post_path, "r", encoding="utf-8") as f:
        markdown_text = f.read()

    narrative = extract_narrative(markdown_text)
    full_text = "\n\n".join(narrative)

    if args.dry_run:
        # sys.stdout's default encoding on Windows is the system codepage
        # (cp1252), not UTF-8 - plain print() silently mangles em-dashes and
        # other non-ASCII characters in the preview. Write UTF-8 bytes
        # directly so --dry-run actually reflects what gets synthesized.
        sys.stdout.buffer.write(full_text.encode("utf-8"))
        sys.stdout.buffer.write(b"\n")

        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            flagged = scan_for_unknown_tokens(narrative, args.voice)
            letter_flagged = scan_for_letter_spelled_words(narrative, args.voice)
        # Same cp1252-vs-UTF-8 issue as the dry-run text above applies here
        # too - a flagged sentence containing an em-dash or other non-ASCII
        # character would otherwise get mangled by a plain print().
        if flagged:
            lines = [
                f"\nWARNING: {len(flagged)} sentence(s) contain a word/symbol "
                "misaki can't phonemize (would get spelled out letter by "
                "letter in the real audio) - see docs/pronunciation-fixes.md:"
            ]
            lines += [
                f"  - {', '.join(repr(w) for w in words)} in: {sent}"
                for sent, words in flagged
            ]
        else:
            lines = [
                "\nNo unknown words/symbols found (misaki's own scan) - "
                "this doesn't rule out a wrong-but-confident mispronunciation "
                "(e.g. \"stung\"/\"graves\"), only the letter-spelling kind. "
                "Still worth a listen after synthesis."
            ]
        if letter_flagged:
            lines += [
                f"\nWARNING: {len(letter_flagged)} sentence(s) contain a "
                "word spelled out letter-by-letter that's NOT on the "
                "KNOWN_LETTER_SPELLED allowlist - confirm by ear whether "
                "each is actually correct as spelled (like \"HDB\") or "
                "wrong (like \"II\"/\"VII\", which should be a number "
                "word) - see docs/pronunciation-fixes.md:"
            ]
            lines += [
                f"  - {', '.join(repr(w) for w in words)} in: {sent}"
                for sent, words in letter_flagged
            ]
        else:
            lines += [
                "\nNo unreviewed letter-spelled words found (every "
                "ALL-CAPS token read as its own letters is already on the "
                "KNOWN_LETTER_SPELLED allowlist)."
            ]
        sys.stderr.buffer.write(("\n".join(lines) + "\n").encode("utf-8"))
        return

    print(f"Extracted {len(full_text)} characters, {len(narrative)} paragraphs.", file=sys.stderr)
    sentences = synthesize_with_timing(narrative, args.voice, args.out_path,
                                       jobs=args.jobs, use_cache=not args.no_cache,
                                       clone=args.clone, clone_ref=args.clone_ref,
                                       speakers=speakers, cast=cast, script=script,
                                       pauses=pauses, level_cap=args.level_sentences, wav_copy=args.wav_copy)
    base = os.path.splitext(args.out_path)[0]
    # Which voice made this audio, for the AI-voice disclosure that
    # stage_youtube_text.py writes into the upload text (step 9). Written on
    # every run, so a re-run without --clone switches the disclosure back.
    with open(f"{base}.voice.json", "w", encoding="utf-8") as f:
        meta = {"voice": args.voice, "clone": args.clone}
        if speakers is not None:
            from collections import Counter
            used = Counter(s["speaker"] for s in sentences)
            meta["cast"] = {t: cast[t].split("@", 1)[0] for t in sorted(used)}
            meta["gain_db"] = {t: float(cast[t].split("@", 1)[1]) if "@" in cast[t] else 0.0 for t in sorted(used)}
            meta["sentences_per_speaker"] = dict(sorted(used.items()))
            meta["speakers_file"] = os.path.abspath(args.script or args.speakers)
            if args.script:
                meta["placeholders"] = [i for i, s in enumerate(sentences) if not s["text"]]
        if args.pauses:
            meta["pauses_file"] = os.path.abspath(args.pauses)
        if args.level_sentences:
            meta["level_sentences_cap_db"] = args.level_sentences
        json.dump(meta, f, ensure_ascii=False)
    print(f"Wrote {args.out_path}, {base}.timing.json, {base}.srt, {base}.voice.json "
          f"({len(sentences)} sentences)", file=sys.stderr)


if __name__ == "__main__":
    main()
