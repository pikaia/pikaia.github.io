"""Short config for the Pulau Hantu post - a synopsis re-cut.

Built with: python scripts/build_short_audio.py pulau-hantu-the-ghost-island-divers-love 1,11,21,29,37,43,45,51,59,70,80,87
(12 sentences, 154.97s - under the 3-minute
Shorts ceiling with margin, and well over TikTok's
1-minute floor.)

The post's points, and the sentences that carry each:
1. Ghost island, no ferry. (s1)
2. The two warriors became the islets. (s11)
3. An island with almost no past. (s21)
4. The 1974-75 reclamation made it one island. (s29)
5. Among Singapore's richest reefs. (s37)
6. The lagoon's Vulnerable sea star. (s43)
7. The divers' best-known site. (s45)
8. The Hantu Blog, from 2003. (s51)
9. Protection proposed, never enacted. (s59)
10. Charter boat is the only way out. (s70)
11. Inside the Western Island footprint. (s80)
12. The closing line: never remade. (s87)

Compression casualties, noted honestly: the Keppel name
trap and the tides, Project Noah's filtered-lagoon detail
and the Blue Plans' two rounds, the camping and toilets
detail, the 590-hectare reef estimate and the MPs'
questions - the spine (ghost name, legend, empty past,
reclamation, reef, sea star, divers, blog, no protection,
charter access, Western Island, closing) is intact.

Every slide is letterboxed and carries its photo title,
as in the main config. All Short titles are 42 characters
or under (standing rule, 2026-11-24). All four THUMBNAIL
keys (HERO, SEASTAR, ELYSIA, JETTY) are in IMAGES and all
four are used by Short slides.
"""

WIDTH, HEIGHT = 1080, 1920

IMAGES = {
    "HERO": "https://upload.wikimedia.org/wikipedia/commons/d/d6/View_from_jetty_at_Pulau_Hantu_Besar_looking_east_towards_Pulau_Hantu_Kecil.jpg",
    "COCONUT": "https://upload.wikimedia.org/wikipedia/commons/0/07/Path_passing_under_coconut_trees_on_Pulau_Hantu_Besar.jpg",
    "MAP1945": "https://upload.wikimedia.org/wikipedia/commons/4/40/Singapore_-_Pulau_Hantu_map_1945.jpg",
    "LAGOON": "https://upload.wikimedia.org/wikipedia/commons/8/81/Artificial_lagoon_on_Pulau_Hantu_Besar.jpg",
    "SEASTAR": "https://upload.wikimedia.org/wikipedia/commons/f/ff/Icon_Seastar%2C_Pulau_Hantu%2C_Singapore_%283299250913%29.jpg",
    "SEASTARP": "https://upload.wikimedia.org/wikipedia/commons/2/2c/Icon_Seastar%2C_Pulau_Hantu%2C_Singapore_%283299252247%29.jpg",
    "ELYSIA": "https://upload.wikimedia.org/wikipedia/commons/5/5c/Elysia_Ornata.jpg",
    "FLATWORM": "https://upload.wikimedia.org/wikipedia/commons/0/08/Marine_flatworm%2C_Pulau_Hantu%2C_Singapore_%283076700249%29.jpg",
    "JETTY": "https://upload.wikimedia.org/wikipedia/commons/2/25/Jetty_at_Pulau_Hantu_Besar.jpg",
    "LOCATOR": "https://upload.wikimedia.org/wikipedia/commons/a/af/Pulau_Hantu_locator_map.png",
    "JETTYDOWN": "https://upload.wikimedia.org/wikipedia/commons/8/80/View_looking_down_jetty_at_Pulau_Hantu_Besar.jpg",
}

CREDITS = {}

_E = "ease-in-out"
_LB = {"type": "letterbox", "zoom": [1.0, 1.03, 1.06], "pan": [(0.5, 0.5)] * 3, "ease": _E}

SLIDES = [
    {"img": "HERO", **_LB, "title": "Two islets, no ferry, one ghost name"},  # 0  (s1) (12.38s)
    {"img": "COCONUT", **_LB, "title": "The warriors became the islets"},  # 1  (s11) (9.10s)
    {"img": "MAP1945", **_LB, "title": "An island with almost no past"},  # 2  (s21) (3.23s)
    {"img": "LAGOON", **_LB, "title": "1974-75: sand made it one island"},  # 3  (s29) (17.15s)
    {"img": "SEASTAR", **_LB, "title": "Among Singapore's richest reefs"},  # 4  (s37) (16.32s)
    {"img": "SEASTARP", **_LB, "title": "The lagoon's Vulnerable sea star"},  # 5  (s43) (18.55s)
    {"img": "ELYSIA", **_LB, "title": "The divers' home ground"},  # 6  (s45) (6.92s)
    {"img": "FLATWORM", **_LB, "title": "The Hantu Blog, from 2003"},  # 7  (s51) (16.70s)
    {"img": "LAGOON", **_LB, "title": "Protection proposed, never given"},  # 8  (s59) (5.05s)
    {"img": "JETTY", **_LB, "title": "Charter boat from West Coast Pier"},  # 9  (s70) (17.93s)
    {"img": "LOCATOR", **_LB, "title": "Inside the Western Island footprint"},  # 10  (s80) (15.25s)
    {"img": "JETTYDOWN", **_LB, "title": "The island that was never remade"},  # 11  (s87) (16.40s)
]

SCHEDULE = [
    (0.000, 0), (12.375, 1), (21.475, 2),
    (24.700, 3), (41.850, 4), (58.175, 5),
    (76.725, 6), (83.650, 7), (100.350, 8),
    (105.400, 9), (123.325, 10), (138.575, 11)
]
TOTAL_DURATION = 154.975
TIMING_JSON = "audio/pulau-hantu-the-ghost-island-divers-love-short.timing.json"

BURN_CAPTIONS = True
CAPTION_FONT_RATIO = 0.032
CAPTION_MAX_WIDTH_FRAC = 0.86
CAPTION_Y_FRAC = 0.70
