"""Raffles Lighthouse: The Light on Pulau Satumu - full video config.

Pool: the 12 images of the finished post + gallery (set asserted
equal at generation). Named-place audit: the Pedra Branca and
Horsburgh sentences ride on Raffles' own tower or the locator map,
never on another island's photograph; the Sisters' Islands Marine
Park sentence sits under Satumu's own jetty, not under Biola or
Senang; Biola and Senang appear only under neighbour/seascape
beats; the Bukom and Jurong Island sentence rides on the Western
Islands panorama. The locator map, the Mao Kun map and the
panorama are letterboxed. 41 slides, 790.775s.
"""

IMAGES = {
    "HERO": "https://upload.wikimedia.org/wikipedia/commons/c/cd/Pulau_Satumu%2C_Singapore_-_20110227-03.jpg",
    "MAP": "https://upload.wikimedia.org/wikipedia/commons/9/9d/Raffles_Lighthouse_locator_map.png",
    "WORM": "https://upload.wikimedia.org/wikipedia/commons/0/07/Raffles_Lighthouse_%2814946059715%29.jpg",
    "FLOAT": "https://upload.wikimedia.org/wikipedia/commons/9/90/Raffles_Lighthouse.jpg",
    "JACK2": "https://upload.wikimedia.org/wikipedia/commons/a/ad/Pulau_Satumu%2C_Singapore_-_20110227-02.jpg",
    "GLAZE": "https://upload.wikimedia.org/wikipedia/commons/d/df/Lattice_frames_for_glass_housing%2C_Raffles_Lighthouse_%2814942794381%29.jpg",
    "JETTY": "https://upload.wikimedia.org/wikipedia/commons/9/93/Raffles_Lighthouse%2C_Singapore_-_20140720.jpg",
    "PANO": "https://upload.wikimedia.org/wikipedia/commons/d/da/Western_Islands%2C_panorama%2C_Nov_06.jpg",
    "WHOLE": "https://upload.wikimedia.org/wikipedia/commons/1/1a/Pulau_Satumu%2C_Singapore_-_20110227-01.jpg",
    "BIOLA": "https://upload.wikimedia.org/wikipedia/commons/a/a1/Pulau_Biola%2C_Singapore_-_20110227.jpg",
    "SENANG": "https://upload.wikimedia.org/wikipedia/commons/7/75/Pulau_Senang.jpg",
    "MAOKUN": "https://upload.wikimedia.org/wikipedia/commons/b/bd/Mao_Kun_map_-_Singapore.png",
}

CREDITS = {}

THUMBNAIL = [
    {"img": "HERO", "pan": (0.5, 0.5)},
    {"img": "WHOLE", "pan": (0.5, 0.5)},
    {"img": "WORM", "pan": (0.5, 0.5)},
    {"img": "JACK2", "pan": (0.5, 0.5)},
]

_E = "ease-in-out"

SLIDES = [
    # 1 (s0) (3.90s)
    {"img": "HERO", **{"type": "cover", "title": "Raffles Lighthouse, Pulau Satumu", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 2 (s1-2) (14.45s)
    {"img": "WHOLE", **{"type": "cover", "title": "The whole island in one frame", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 3 (s3-4) (23.57s)
    {"img": "JACK2", **{"type": "cover", "title": "The western light on Pulau Satumu", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 4 (s5-7) (24.75s)
    {"img": "MAP", **{"type": "letterbox", "title": "Two doors of the strait", "zoom": [1.0, 1.03, 1.06], "pan": [[0.5, 0.5]]*3, "ease": "linear"}},
    # 5 (s8-9) (17.98s)
    {"img": "MAP", **{"type": "letterbox", "title": "The 1838 proposal", "zoom": [1.0, 1.03, 1.06], "pan": [[0.5, 0.5]]*3, "ease": "linear"}},
    # 6 (s10-12) (24.02s)
    {"img": "WHOLE", **{"type": "cover", "title": "Coney Island, chosen for its position", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 7 (s13-14) (14.55s)
    {"img": "HERO", **{"type": "cover", "title": "Still marking the southernmost point", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 8 (s15-17) (24.18s)
    {"img": "WORM", **{"type": "cover", "title": "The foreman designs the second light", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 9 (s18) (21.05s)
    {"img": "JACK2", **{"type": "cover", "title": "The foundation stone, 1854", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 10 (s19) (10.90s)
    {"img": "HERO", **{"type": "cover", "title": "Four years after Horsburgh's stone", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 11 (s20-21) (25.40s)
    {"img": "FLOAT", **{"type": "cover", "title": "The stone's inscription", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 12 (s22) (13.62s)
    {"img": "WORM", **{"type": "cover", "title": "A round granite tower, 29 metres", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 13 (s23) (21.52s)
    {"img": "FLOAT", **{"type": "cover", "title": "Built with convict labour", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 14 (s24) (9.38s)
    {"img": "GLAZE", **{"type": "cover", "title": "The third-order dioptric light", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 15 (s25-27) (28.30s)
    {"img": "JACK2", **{"type": "cover", "title": "The disputed first night", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 16 (s28) (8.45s)
    {"img": "HERO", **{"type": "cover", "title": "The western door lit, 1855", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 17 (s29-30) (22.20s)
    {"img": "MAOKUN", **{"type": "letterbox", "title": "The straits on the Mao Kun map", "zoom": [1.0, 1.03, 1.06], "pan": [[0.5, 0.5]]*3, "ease": "linear"}},
    # 18 (s31-33) (22.77s)
    {"img": "MAP", **{"type": "letterbox", "title": "Satumu: one-tree island", "zoom": [1.0, 1.03, 1.06], "pan": [[0.5, 0.5]]*3, "ease": "linear"}},
    # 19 (s34-35) (9.85s)
    {"img": "BIOLA", **{"type": "cover", "title": "The little neighbour, Pulau Biola", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 20 (s36-37) (24.40s)
    {"img": "WHOLE", **{"type": "cover", "title": "A rock grown twenty-fold", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 21 (s38-39) (20.25s)
    {"img": "GLAZE", **{"type": "cover", "title": "The 1905 kerosene mantle", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 22 (s40-41) (22.52s)
    {"img": "JETTY", **{"type": "cover", "title": "Electric light, 1968", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 23 (s42-43) (24.82s)
    {"img": "GLAZE", **{"type": "cover", "title": "The solar rotating beacon, 1988", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 24 (s44-46) (20.18s)
    {"img": "HERO", **{"type": "cover", "title": "Three flashes every 20 seconds", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 25 (s47-49) (11.38s)
    {"img": "JETTY", **{"type": "cover", "title": "The keepers stayed", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 26 (s50-52) (27.30s)
    {"img": "JACK2", **{"type": "cover", "title": "From seven keepers to two", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 27 (s53) (9.43s)
    {"img": "WHOLE", **{"type": "cover", "title": "Ten days on, ten days off", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 28 (s54) (21.52s)
    {"img": "JETTY", **{"type": "cover", "title": "The lightkeeper's work", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 29 (s55-56) (14.88s)
    {"img": "FLOAT", **{"type": "cover", "title": "The last two staffed lights", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 30 (s57-59) (26.25s)
    {"img": "JACK2", **{"type": "cover", "title": "The museum in the generator room", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 31 (s60-62) (27.23s)
    {"img": "PANO", **{"type": "letterbox", "title": "The reef, studied since 2005", "zoom": [1.0, 1.03, 1.06], "pan": [[0.5, 0.5]]*3, "ease": "linear"}},
    # 32 (s63-64) (17.77s)
    {"img": "JETTY", **{"type": "cover", "title": "Outside the marine park", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 33 (s65-66) (28.23s)
    {"img": "SENANG", **{"type": "cover", "title": "Tidal turbines in the strait", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 34 (s67-69) (27.05s)
    {"img": "HERO", **{"type": "cover", "title": "A test bed for the newest energy", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 35 (s70-71) (21.43s)
    {"img": "JETTY", **{"type": "cover", "title": "Out of bounds for most of its life", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 36 (s72) (20.60s)
    {"img": "JACK2", **{"type": "cover", "title": "The first open house, 2014", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 37 (s73-74) (28.75s)
    {"img": "WHOLE", **{"type": "cover", "title": "Tours from Marina South Pier", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 38 (s75) (13.38s)
    {"img": "WORM", **{"type": "cover", "title": "The climb, now restricted", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 39 (s76-78) (15.38s)
    {"img": "PANO", **{"type": "letterbox", "title": "The light you can visit", "zoom": [1.0, 1.03, 1.06], "pan": [[0.5, 0.5]]*3, "ease": "linear"}},
    # 40 (s79) (15.53s)
    {"img": "PANO", **{"type": "letterbox", "title": "Past Bukom and Jurong Island", "zoom": [1.0, 1.03, 1.06], "pan": [[0.5, 0.5]]*3, "ease": "linear"}},
    # 41 (s80) (11.68s)
    {"img": "HERO", **{"type": "cover", "title": "Lit every night since 1855", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
]

SCHEDULE = [
    (0, 0), (3.9, 1), (18.35, 2),
    (41.925, 3), (66.675, 4), (84.65, 5),
    (108.675, 6), (123.225, 7), (147.4, 8),
    (168.45, 9), (179.35, 10), (204.75, 11),
    (218.375, 12), (239.9, 13), (249.275, 14),
    (277.575, 15), (286.025, 16), (308.225, 17),
    (331, 18), (340.85, 19), (365.25, 20),
    (385.5, 21), (408.025, 22), (432.85, 23),
    (453.025, 24), (464.4, 25), (491.7, 26),
    (501.125, 27), (522.65, 28), (537.525, 29),
    (563.775, 30), (591, 31), (608.775, 32),
    (637, 33), (664.05, 34), (685.475, 35),
    (706.075, 36), (734.825, 37), (748.2, 38),
    (763.575, 39), (779.1, 40),
]

TOTAL_DURATION = 790.775
TIMING_JSON = "audio/raffles-lighthouse-the-light-on-pulau-satumu.timing.json"
AVATAR = {"ranges": [(0, 30), (-30, None)], "motion": True}
