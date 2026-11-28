"""Video config for the Pulau Hantu post.

The pool is the post and gallery's twenty pictures: the
two-islets view from Besar's jetty and the view down it,
the 1945 chart and a locator map, the 1951 view from
Blakang Mati, the swimming lagoon, the breakwater under
the Busing refinery, two paths and a shelter, and the
reef life - two icon sea stars, two frames of the ornate
sea slug Elysia ornata, Hermann's sea cucumber, a marine
flatworm, an Arabian cowry, a brown feather star and a
long-spined urchin.

Named-place audit: no sentence naming a place runs under
a different named place's photograph. Bukom and Busing
are named in the opening and reef passages, which run on
Hantu's own views (the breakwater photograph itself shows
the Busing refinery across the water, as its caption
says). Kusu (s32-34) runs on Hantu's shelter and tree
path, the Sisters' Islands (s67) on the Hantu hero view,
Chek Jawa (s43) on the sea star the sentence is about,
and West Coast Pier (s70) on Hantu's jetty with a title
that names only the charter, not the pier. The 1945 chart
and the locator maps are letterboxed, never cover-cropped.

52 slides, 914.18s. No slide over 30s; the longest dwell
is 27.77s. Narration: Kokoro with the OpenVoice clone.
Pronunciation: 4 overrides filed 2026-11-28, NOT
ear-verified yet. AVATAR: first and last 30s, cartoon
with motion.
"""

IMAGES = {
    "HERO": "https://upload.wikimedia.org/wikipedia/commons/d/d6/View_from_jetty_at_Pulau_Hantu_Besar_looking_east_towards_Pulau_Hantu_Kecil.jpg",
    "MAP1945": "https://upload.wikimedia.org/wikipedia/commons/4/40/Singapore_-_Pulau_Hantu_map_1945.jpg",
    "VIEW1951": "https://upload.wikimedia.org/wikipedia/commons/a/ac/Singapore_-_Keppel_Harb_1952.jpg",
    "LAGOON": "https://upload.wikimedia.org/wikipedia/commons/8/81/Artificial_lagoon_on_Pulau_Hantu_Besar.jpg",
    "BREAKWATER": "https://upload.wikimedia.org/wikipedia/commons/e/eb/Breakwater_on_Pulau_Hantu_Besar_with_oil_refinery_facilities_on_Pulau_Busing.jpg",
    "SEASTAR": "https://upload.wikimedia.org/wikipedia/commons/f/ff/Icon_Seastar%2C_Pulau_Hantu%2C_Singapore_%283299250913%29.jpg",
    "ELYSIA": "https://upload.wikimedia.org/wikipedia/commons/5/5c/Elysia_Ornata.jpg",
    "CUCUMBER": "https://upload.wikimedia.org/wikipedia/commons/a/a7/Hermann%27s_sea_cucumber_%28Stichopus_herrmanni%29_%289669506135%29.jpg",
    "JETTY": "https://upload.wikimedia.org/wikipedia/commons/2/25/Jetty_at_Pulau_Hantu_Besar.jpg",
    "PATH": "https://upload.wikimedia.org/wikipedia/commons/8/83/Path_passing_under_trees_on_Pulau_Hantu_Besar.jpg",
    "JETTYDOWN": "https://upload.wikimedia.org/wikipedia/commons/8/80/View_looking_down_jetty_at_Pulau_Hantu_Besar.jpg",
    "COCONUT": "https://upload.wikimedia.org/wikipedia/commons/0/07/Path_passing_under_coconut_trees_on_Pulau_Hantu_Besar.jpg",
    "SHELTER": "https://upload.wikimedia.org/wikipedia/commons/f/f8/Park_shelter_on_Pulau_Hantu_Besar.jpg",
    "LOCATOR": "https://upload.wikimedia.org/wikipedia/commons/a/af/Pulau_Hantu_locator_map.png",
    "SEASTARP": "https://upload.wikimedia.org/wikipedia/commons/2/2c/Icon_Seastar%2C_Pulau_Hantu%2C_Singapore_%283299252247%29.jpg",
    "FLATWORM": "https://upload.wikimedia.org/wikipedia/commons/0/08/Marine_flatworm%2C_Pulau_Hantu%2C_Singapore_%283076700249%29.jpg",
    "ELYSIA2": "https://upload.wikimedia.org/wikipedia/commons/6/64/Elysia_Ornata_2.jpg",
    "COWRY": "https://upload.wikimedia.org/wikipedia/commons/2/2f/Mauritia_arabica_347281242.jpg",
    "FEATHER": "https://upload.wikimedia.org/wikipedia/commons/4/44/Brown_feather_star.jpg",
    "URCHIN": "https://upload.wikimedia.org/wikipedia/commons/6/67/Long-spined_black_sea_urchin_%28Diadema_setosum%29.jpg",
}

# Every image is captioned in the post or its gallery.
CREDITS = {}

# The channel's 2x2 thumbnail grid, in story order: the
# two islets, the reef's sea star, the ornate slug, the jetty.
THUMBNAIL = [
    {"img": "HERO", "pan": (0.5, 0.5)},
    {"img": "SEASTAR", "pan": (0.5, 0.5)},
    {"img": "ELYSIA", "pan": (0.5, 0.5)},
    {"img": "JETTY", "pan": (0.5, 0.5)},
]

_E = "ease-in-out"

SLIDES = [
    {"img": "HERO", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Two islets from Besar's jetty"},  # 0  (s0-2) (21.10s)
    {"img": "LOCATOR", **{"type": "letterbox", "zoom": [1.0, 1.0, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]], "ease": "linear"}, "title": "Big Ghost and Little Ghost"},  # 1  (s3-4) (20.90s)
    {"img": "PATH", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The warriors' duel"},  # 2  (s5-6) (16.62s)
    {"img": "COCONUT", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "They fought on under the water"},  # 3  (s7-8) (12.65s)
    {"img": "JETTYDOWN", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Blinded, they ran each other through"},  # 4  (s9) (9.97s)
    {"img": "BREAKWATER", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The warriors became islets"},  # 5  (s10-11) (22.07s)
    {"img": "LAGOON", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Or the island's disappearing middle"},  # 6  (s12-13) (15.90s)
    {"img": "JETTY", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "One island, then two again"},  # 7  (s14-15) (20.43s)
    {"img": "LOCATOR", **{"type": "letterbox", "zoom": [1.0, 1.0, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]], "ease": "linear"}, "title": "The other Pulau Hantu, at Keppel"},  # 8  (s16-18) (25.70s)
    {"img": "HERO", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Before 1983, check which island"},  # 9  (s19) (7.80s)
    {"img": "VIEW1951", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "A documented past - almost none"},  # 10  (s20-21) (12.03s)
    {"img": "MAP1945", **{"type": "letterbox", "zoom": [1.0, 1.0, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]], "ease": "linear"}, "title": "On the charts, 1945"},  # 11  (s22) (12.95s)
    {"img": "COCONUT", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Uninhabited, and said to be haunted"},  # 12  (s23-24) (21.02s)
    {"img": "VIEW1951", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Distance and water, 1951"},  # 13  (s25-26) (24.20s)
    {"img": "BREAKWATER", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The one remake: for pleasure"},  # 14  (s27-28) (15.68s)
    {"img": "LAGOON", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The buried reef flat became a lagoon"},  # 15  (s29-30) (26.55s)
    {"img": "BREAKWATER", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The fill stopped at the reef crest"},  # 16  (s31) (8.38s)
    {"img": "SHELTER", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Lagoons, jetties, hawker centres"},  # 17  (s32-33) (19.93s)
    {"img": "PATH", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The original island, under the trees"},  # 18  (s34-35) (22.88s)
    {"img": "SEASTARP", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The surprise is in the water"},  # 19  (s36-37) (20.38s)
    {"img": "ELYSIA", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Mushroom corals, clownfish, clams"},  # 20  (s38) (13.60s)
    {"img": "CUCUMBER", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Surveyed since the 1950s"},  # 21  (s39-40) (22.88s)
    {"img": "URCHIN", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The lagoon recolonised itself"},  # 22  (s41-42) (21.05s)
    {"img": "SEASTAR", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The lagoon's common sea star"},  # 23  (s43) (18.55s)
    {"img": "JETTY", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The divers' congregation"},  # 24  (s44-45) (11.45s)
    {"img": "FEATHER", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Pilings encrusted with life"},  # 25  (s46) (12.80s)
    {"img": "COWRY", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Warm water, a few metres of vis"},  # 26  (s47-48) (10.82s)
    {"img": "ELYSIA2", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Macro life: the small and strange"},  # 27  (s49) (15.00s)
    {"img": "FLATWORM", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Hantu Blog, from 2003"},  # 28  (s50-51) (21.95s)
    {"img": "CUCUMBER", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Singapore's only non-profit dive group"},  # 29  (s52-53) (22.52s)
    {"img": "ELYSIA", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "800 divers taken out by 2010"},  # 30  (s54-55) (19.57s)
    {"img": "SEASTARP", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Why dive Singapore? It's theirs"},  # 31  (s56-57) (19.77s)
    {"img": "JETTYDOWN", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The ghost became a badge"},  # 32  (s58) (4.28s)
    {"img": "LAGOON", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Protected three times on paper"},  # 33  (s59-60) (7.03s)
    {"img": "BREAKWATER", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "A $100,000 census, a filtered lagoon"},  # 34  (s61) (27.30s)
    {"img": "URCHIN", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The sanctuary did not survive"},  # 35  (s62-63) (17.75s)
    {"img": "LOCATOR", **{"type": "letterbox", "zoom": [1.0, 1.0, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]], "ease": "linear"}, "title": "The Blue Plans named it twice"},  # 36  (s64-65) (27.77s)
    {"img": "HERO", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The marine park went elsewhere"},  # 37  (s66-67) (10.15s)
    {"img": "SHELTER", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Valued, visited - unprotected"},  # 38  (s68) (17.38s)
    {"img": "JETTY", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "No ferry - charter boat only"},  # 39  (s69-70) (19.93s)
    {"img": "JETTYDOWN", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "A jetty on each islet"},  # 40  (s71-72) (19.97s)
    {"img": "LAGOON", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Wade the lagoon at low tide"},  # 41  (s73-74) (14.20s)
    {"img": "SHELTER", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "A day on the quiet island"},  # 42  (s75) (18.70s)
    {"img": "PATH", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Paths under the trees"},  # 43  (s76) (12.10s)
    {"img": "BREAKWATER", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Western Island plan, 2026"},  # 44  (s77) (26.85s)
    {"img": "COCONUT", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Semakau, Bukom, Sudong were named"},  # 45  (s78-79) (9.43s)
    {"img": "LOCATOR", **{"type": "letterbox", "zoom": [1.0, 1.0, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]], "ease": "linear"}, "title": "Inside the indicated footprint"},  # 46  (s80-81) (23.40s)
    {"img": "VIEW1951", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Studies and engagement to come"},  # 47  (s82) (17.43s)
    {"img": "SEASTAR", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "590 hectares of reef at stake"},  # 48  (s83-84) (24.92s)
    {"img": "FEATHER", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Mother reefs, 8,000 years old"},  # 49  (s85-86) (26.80s)
    {"img": "HERO", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Five centuries a legend"},  # 50  (s87) (16.40s)
    {"img": "JETTYDOWN", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Whether it stays that way"},  # 51  (s88) (5.30s)
]

SCHEDULE = [
    (0.000, 0), (21.100, 1), (42.000, 2),
    (58.625, 3), (71.275, 4), (81.250, 5),
    (103.325, 6), (119.225, 7), (139.650, 8),
    (165.350, 9), (173.150, 10), (185.175, 11),
    (198.125, 12), (219.150, 13), (243.350, 14),
    (259.025, 15), (285.575, 16), (293.950, 17),
    (313.875, 18), (336.750, 19), (357.125, 20),
    (370.725, 21), (393.600, 22), (414.650, 23),
    (433.200, 24), (444.650, 25), (457.450, 26),
    (468.275, 27), (483.275, 28), (505.225, 29),
    (527.750, 30), (547.325, 31), (567.100, 32),
    (571.375, 33), (578.400, 34), (605.700, 35),
    (623.450, 36), (651.225, 37), (661.375, 38),
    (678.750, 39), (698.675, 40), (718.650, 41),
    (732.850, 42), (751.550, 43), (763.650, 44),
    (790.500, 45), (799.925, 46), (823.325, 47),
    (840.750, 48), (865.675, 49), (892.475, 50),
    (908.875, 51)
]
TOTAL_DURATION = 914.175
TIMING_JSON = "audio/pulau-hantu-the-ghost-island-divers-love.timing.json"

AVATAR = {"ranges": [(0, 30), (-30, None)], "motion": True}
