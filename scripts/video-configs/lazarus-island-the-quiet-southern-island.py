"""Video config for the Lazarus Island post.

The pool is the post and gallery's twenty pictures: the
lagoon panorama and lagoon views, three aerials of the
linked islands, the causeway from both series, the
Seringat cove boats of 2011, the hilltop views and forest
path, the locator map, the tiny houses and glamping
tents, the container store, the camping map board and a
senduduk flower.

Named-place audit: no sentence naming a place runs under
a different named place's photograph. Seringat is named
at s34, s45, s53 and s68: s34 runs on the aerial of the
merged island, s45 on the Seringat cove boats themselves,
s53 on the tiny houses that stand on Seringat, and s68 on
the causeway at the Seringat jetty end. Kusu is named at
s23-24 and s63, which run on the forest path, the
Seringat boats and the lagoon - none of them a Kusu
photograph. Marina Bay (s3) and Marina South Pier (s48,
s68) run on the causeway and the beach, never on a
photograph of the pier. Pasir Panjang (s60) runs on the
southern-shore view. Pulau Hantu (s66) runs on the hero
lagoon view. The locator map and the camping map board
are letterboxed, never cover-cropped.

47 slides, 829.90s. One dwell over 30s: slide 21 carries
s36 alone (31.45s) - the sentence cannot be split. The
next longest is 29.83s. Narration: Kokoro with the
OpenVoice clone. Pronunciation: 7 overrides filed
2026-11-28, NOT ear-verified yet. AVATAR: first and last
30s, cartoon with motion.
"""

IMAGES = {
    "HERO": "https://upload.wikimedia.org/wikipedia/commons/7/7a/Lazarus_Beach%2C_Singapore_SF0001.jpg",
    "AERIAL1": "https://upload.wikimedia.org/wikipedia/commons/0/0a/Aerial_panorama_of_Singapore_facing_the_Singapore_skyline.jpg",
    "LAGOON23": "https://upload.wikimedia.org/wikipedia/commons/e/e6/Lazarus_Island_lagoon_2023.jpg",
    "BEACH21": "https://upload.wikimedia.org/wikipedia/commons/5/53/Lazarus_Island_Beach.jpg",
    "CAUSE13": "https://upload.wikimedia.org/wikipedia/commons/0/0a/Saint_John%27s_Island_link_with_Lazarus_Island_17-05-2024%2813%29.jpg",
    "MAPBOARD": "https://upload.wikimedia.org/wikipedia/commons/d/dc/Lazarus_Island_17-05-2024%2826%29.jpg",
    "TINY": "https://upload.wikimedia.org/wikipedia/commons/f/f6/Tiny_Away_Escape_at_Lazarus_Island_SF0001.jpg",
    "GLAMP": "https://upload.wikimedia.org/wikipedia/commons/5/55/Into_the_Woods_at_Lazarus_Island_SF0001.jpg",
    "STORE": "https://upload.wikimedia.org/wikipedia/commons/8/83/Lazarus_Island_17-05-2024%2828%29.jpg",
    "LAGOON17": "https://upload.wikimedia.org/wikipedia/commons/e/eb/Lazarus_Island_17-05-2024%2817%29.jpg",
    "AERIAL2": "https://upload.wikimedia.org/wikipedia/commons/3/3a/Saint_John%27s_Island_in_Singapore_facing_the_city.jpg",
    "AERIAL3": "https://upload.wikimedia.org/wikipedia/commons/8/8a/St_John%27s_Island_Panorama.jpg",
    "BEACH23": "https://upload.wikimedia.org/wikipedia/commons/9/95/Lazarus_Island_Beach_%282023%29.jpg",
    "CAUSE23": "https://upload.wikimedia.org/wikipedia/commons/c/c4/St_John%27s_Island_-_Lazarus_Causeway_in_2023.jpg",
    "VIEWPT": "https://upload.wikimedia.org/wikipedia/commons/8/8f/Lazarus_Island_View_Point_%282023%29.jpg",
    "BOATS": "https://upload.wikimedia.org/wikipedia/commons/3/34/Boats_in_a_cove_at_Pulau_Seringat%2C_Singapore_-_20110227-01.jpg",
    "HILLS": "https://upload.wikimedia.org/wikipedia/commons/5/51/Southern_view_from_Lazarus_Island_hilltop%2C_2023.jpg",
    "PATH": "https://upload.wikimedia.org/wikipedia/commons/0/09/Forest_path%2C_Lazarus_Island%2C_Singapore_2023.jpg",
    "LOCATOR": "https://upload.wikimedia.org/wikipedia/commons/2/24/Pulau_Sakijang_Pelepah_locator_map.png",
    "FLOWER": "https://upload.wikimedia.org/wikipedia/commons/e/e7/Melastoma_malabathricum_on_Lazarus_Island_hilltop%2C_2023.jpg",
}

# Every image is captioned in the post or its gallery.
CREDITS = {}

# The channel's 2x2 thumbnail grid, in story order: the
# lagoon, the causeway, the merged island, the tiny houses.
THUMBNAIL = [
    {"img": "HERO", "pan": (0.5, 0.5)},
    {"img": "CAUSE13", "pan": (0.5, 0.5)},
    {"img": "AERIAL1", "pan": (0.5, 0.5)},
    {"img": "TINY", "pan": (0.5, 0.5)},
]

_E = "ease-in-out"

SLIDES = [
    {"img": "HERO", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The lagoon beach, Lazarus Island"},  # 0  (s0-1) (7.07s)
    {"img": "CAUSE13", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The causeway from St John's"},  # 1  (s2-3) (29.77s)
    {"img": "AERIAL2", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Sekijang pair from the air"},  # 2  (s4-5) (11.38s)
    {"img": "LOCATOR", **{"type": "letterbox", "zoom": [1.0, 1.0, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]], "ease": "linear"}, "title": "Pulau Sekijang Pelepah"},  # 3  (s6-7) (22.82s)
    {"img": "PATH", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Names the islanders used"},  # 4  (s8) (20.12s)
    {"img": "AERIAL3", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The two-deer legend"},  # 5  (s9) (24.32s)
    {"img": "HILLS", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "A buck put on the island, 1906"},  # 6  (s10-11) (19.73s)
    {"img": "LOCATOR", **{"type": "letterbox", "zoom": [1.0, 1.0, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]], "ease": "linear"}, "title": "Both charted as St John's"},  # 7  (s12-13) (23.43s)
    {"img": "HERO", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Named for the lazarette"},  # 8  (s14) (7.97s)
    {"img": "CAUSE23", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The lazarette across the water"},  # 9  (s15) (26.60s)
    {"img": "PATH", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Lazaretto, from St Lazarus"},  # 10  (s16-17) (16.48s)
    {"img": "HILLS", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "A leper colony? It was not"},  # 11  (s18-19) (9.97s)
    {"img": "LAGOON23", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Proposed, and never carried out"},  # 12  (s20-21) (27.18s)
    {"img": "PATH", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The graveyard island"},  # 13  (s22-23) (14.38s)
    {"img": "BOATS", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Cheang Hong Lim's petition, 1875"},  # 14  (s24-25) (21.50s)
    {"img": "HILLS", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The station's burial ground"},  # 15  (s26) (18.85s)
    {"img": "CAUSE23", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The confinement sheds"},  # 16  (s27-28) (21.05s)
    {"img": "BOATS", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "A kampong of stilt houses"},  # 17  (s29-31) (29.78s)
    {"img": "AERIAL3", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The last residents leave, 1970s"},  # 18  (s32) (15.68s)
    {"img": "AERIAL1", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Rebuilt: Seringat joined to Lazarus"},  # 19  (s33-34) (23.05s)
    {"img": "LAGOON17", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The made lagoon"},  # 20  (s35) (8.38s)
    {"img": "CAUSE13", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The causeway and the costs"},  # 21  (s36) (31.45s)
    {"img": "HERO", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "A made landscape, settled in"},  # 22  (s37-38) (15.12s)
    {"img": "LAGOON23", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The resort that was planned"},  # 23  (s39-40) (19.98s)
    {"img": "VIEWPT", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Put on hold, 2007 - and left empty"},  # 24  (s41-42) (17.62s)
    {"img": "BEACH23", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Quiet, by decision"},  # 25  (s43-44) (7.30s)
    {"img": "BOATS", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Yachts off Seringat"},  # 26  (s45) (10.45s)
    {"img": "BEACH21", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Discovered in the pandemic"},  # 27  (s46-47) (11.45s)
    {"img": "BEACH23", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Ferries full to the brim"},  # 28  (s48) (21.45s)
    {"img": "LAGOON23", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Carry everything out"},  # 29  (s49) (8.95s)
    {"img": "LAGOON17", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "What the sea delivers"},  # 30  (s50-51) (28.35s)
    {"img": "VIEWPT", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The light-touch turn, 2023"},  # 31  (s52) (12.22s)
    {"img": "TINY", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Tiny houses on Seringat"},  # 32  (s53) (12.90s)
    {"img": "GLAMP", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Glamping by the beach path"},  # 33  (s54) (6.45s)
    {"img": "STORE", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "One shop, weekend hours"},  # 34  (s55) (17.32s)
    {"img": "MAPBOARD", **{"type": "letterbox", "zoom": [1.0, 1.0, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]], "ease": "linear"}, "title": "Camping, by permit"},  # 35  (s56) (8.18s)
    {"img": "GLAMP", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The island's cats"},  # 36  (s57) (9.82s)
    {"img": "TINY", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Last bookings, 31 January 2027"},  # 37  (s58-59) (22.25s)
    {"img": "HILLS", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The oil spill, June 2024"},  # 38  (s60) (23.05s)
    {"img": "FLOWER", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The wild southern shore"},  # 39  (s61-62) (20.82s)
    {"img": "LAGOON17", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The second marine park, announced"},  # 40  (s63-64) (29.50s)
    {"img": "HERO", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Announced - not yet gazetted"},  # 41  (s65-66) (18.98s)
    {"img": "CAUSE23", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "No ferry of its own"},  # 42  (s67) (4.83s)
    {"img": "CAUSE13", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Berthing at Seringat jetty"},  # 43  (s68) (25.43s)
    {"img": "STORE", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Bring water and food"},  # 44  (s69) (6.10s)
    {"img": "BEACH21", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "A resort beach, without the resort"},  # 45  (s70) (16.43s)
    {"img": "HERO", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The quiet island"},  # 46  (s71-73) (24.00s)
]

SCHEDULE = [
    (0.000, 0), (7.075, 1), (36.850, 2),
    (48.225, 3), (71.050, 4), (91.175, 5),
    (115.500, 6), (135.225, 7), (158.650, 8),
    (166.625, 9), (193.225, 10), (209.700, 11),
    (219.675, 12), (246.850, 13), (261.225, 14),
    (282.725, 15), (301.575, 16), (322.625, 17),
    (352.400, 18), (368.075, 19), (391.125, 20),
    (399.500, 21), (430.950, 22), (446.075, 23),
    (466.050, 24), (483.675, 25), (490.975, 26),
    (501.425, 27), (512.875, 28), (534.325, 29),
    (543.275, 30), (571.625, 31), (583.850, 32),
    (596.750, 33), (603.200, 34), (620.525, 35),
    (628.700, 36), (638.525, 37), (660.775, 38),
    (683.825, 39), (704.650, 40), (734.150, 41),
    (753.125, 42), (757.950, 43), (783.375, 44),
    (789.475, 45), (805.900, 46)
]
TOTAL_DURATION = 829.900
TIMING_JSON = "audio/lazarus-island-the-quiet-southern-island.timing.json"

AVATAR = {"ranges": [(0, 30), (-30, None)], "motion": True}
