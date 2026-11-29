"""Short config for the Lazarus Island post - a synopsis re-cut.

Built with: python scripts/build_short_audio.py lazarus-island-the-quiet-southern-island 2,5,14,24,31,34,41,48,53,63,71
(11 sentences, 173.28s - under the 3-minute
Shorts ceiling with margin, and well over TikTok's
1-minute floor.)

The post's points, and the sentences that carry each:
1. No ferry of its own - the causeway walk. (s2)
2. The Sekijang deer-pair names. (s5)
3. Named for the lazarette. (s14)
4. The graveyard island: Cheang Hong Lim's petition. (s24)
5. A kampong island of some 400 villagers. (s31)
6. Seringat glued to Lazarus, 2000-06. (s34)
7. The resort was shelved in 2007. (s41)
8. Discovered in the pandemic. (s48)
9. Tiny houses: the island's first stay. (s53)
10. A second marine park, announced 2024. (s63)
11. The closing line: the quiet island. (s71)

Compression casualties, noted honestly: the two-deer
legend, the leper-colony debunk, the confinement sheds,
the reclamation costs, the pandemic clean-ups, the
glamping and the shop, the cats, the 2024 oil spill and
the not-yet-gazetted status - the spine (no ferry, deer
names, lazarette, graveyard, kampong, merger, shelved
resort, pandemic, tiny houses, marine park, closing) is
intact.

Every slide is letterboxed and carries its photo title,
as in the main config. All Short titles are 42 characters
or under (standing rule, 2026-11-24). All four THUMBNAIL
keys (HERO, CAUSE13, AERIAL1, TINY) are in IMAGES and all
four are used by Short slides.
"""

WIDTH, HEIGHT = 1080, 1920

IMAGES = {
    "CAUSE13": "https://upload.wikimedia.org/wikipedia/commons/0/0a/Saint_John%27s_Island_link_with_Lazarus_Island_17-05-2024%2813%29.jpg",
    "LOCATOR": "https://upload.wikimedia.org/wikipedia/commons/2/24/Pulau_Sakijang_Pelepah_locator_map.png",
    "HERO": "https://upload.wikimedia.org/wikipedia/commons/7/7a/Lazarus_Beach%2C_Singapore_SF0001.jpg",
    "BOATS": "https://upload.wikimedia.org/wikipedia/commons/3/34/Boats_in_a_cove_at_Pulau_Seringat%2C_Singapore_-_20110227-01.jpg",
    "AERIAL3": "https://upload.wikimedia.org/wikipedia/commons/8/8a/St_John%27s_Island_Panorama.jpg",
    "AERIAL1": "https://upload.wikimedia.org/wikipedia/commons/0/0a/Aerial_panorama_of_Singapore_facing_the_Singapore_skyline.jpg",
    "VIEWPT": "https://upload.wikimedia.org/wikipedia/commons/8/8f/Lazarus_Island_View_Point_%282023%29.jpg",
    "BEACH23": "https://upload.wikimedia.org/wikipedia/commons/9/95/Lazarus_Island_Beach_%282023%29.jpg",
    "TINY": "https://upload.wikimedia.org/wikipedia/commons/f/f6/Tiny_Away_Escape_at_Lazarus_Island_SF0001.jpg",
    "LAGOON17": "https://upload.wikimedia.org/wikipedia/commons/e/eb/Lazarus_Island_17-05-2024%2817%29.jpg",
}

CREDITS = {}

_E = "ease-in-out"
_LB = {"type": "letterbox", "zoom": [1.0, 1.03, 1.06], "pan": [(0.5, 0.5)] * 3, "ease": _E}

SLIDES = [
    {"img": "CAUSE13", **_LB, "title": "No ferry - walk the causeway"},  # 0  (s2) (23.20s)
    {"img": "LOCATOR", **_LB, "title": "Pulau Sekijang Pelepah"},  # 1  (s5) (8.47s)
    {"img": "HERO", **_LB, "title": "Named for the lazarette"},  # 2  (s14) (7.97s)
    {"img": "BOATS", **_LB, "title": "The graveyard island"},  # 3  (s24) (19.40s)
    {"img": "AERIAL3", **_LB, "title": "A kampong island"},  # 4  (s31) (21.48s)
    {"img": "AERIAL1", **_LB, "title": "Seringat glued to Lazarus, 2006"},  # 5  (s34) (17.73s)
    {"img": "VIEWPT", **_LB, "title": "The resort was shelved, 2007"},  # 6  (s41) (7.83s)
    {"img": "BEACH23", **_LB, "title": "Discovered in the pandemic"},  # 7  (s48) (21.45s)
    {"img": "TINY", **_LB, "title": "Tiny houses: the first stay"},  # 8  (s53) (12.90s)
    {"img": "LAGOON17", **_LB, "title": "A marine park, announced 2024"},  # 9  (s63) (19.98s)
    {"img": "HERO", **_LB, "title": "The quiet island"},  # 10  (s71) (12.88s)
]

SCHEDULE = [
    (0.000, 0), (23.200, 1), (31.675, 2),
    (39.650, 3), (59.050, 4), (80.525, 5),
    (98.250, 6), (106.075, 7), (127.525, 8),
    (140.425, 9), (160.400, 10)
]
TOTAL_DURATION = 173.275
TIMING_JSON = "audio/lazarus-island-the-quiet-southern-island-short.timing.json"

BURN_CAPTIONS = True
CAPTION_FONT_RATIO = 0.032
CAPTION_MAX_WIDTH_FRAC = 0.86
CAPTION_Y_FRAC = 0.70
