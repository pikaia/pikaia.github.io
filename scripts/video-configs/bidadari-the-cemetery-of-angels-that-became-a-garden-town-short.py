"""Bidadari - Short (vertical) config. Pick [0, 2, 4, 14, 17, 23, 27, 33, 36, 37, 42, 44, 48, 50, 52, 55] (178.1s of the full narration)."""

WIDTH, HEIGHT = 1080, 1920

IMAGES = {
    'GATES': 'https://upload.wikimedia.org/wikipedia/commons/5/58/Gate_of_the_former_Bidadari_Cemetery%2C_Bidadari_Garden%2C_Singapore_-_20121008-02.jpg',
    'POSTCARD': 'https://upload.wikimedia.org/wikipedia/commons/6/6c/Gates_of_Bidadari_Cemetery.jpg',
    'MUSLIM': 'https://upload.wikimedia.org/wikipedia/commons/2/2d/Muslim_gravestones_in_Bidadari_Garden%2C_Singapore_-_20121008.jpg',
    'AHMAD': 'https://upload.wikimedia.org/wikipedia/commons/f/fa/Gravestone_of_Ahmad_bin_Ibrahim%2C_Bidadari_Garden%2C_Singapore_-_20121008-01.jpg',
    'BANYAN': 'https://upload.wikimedia.org/wikipedia/commons/c/c2/Banyan_tree_3.jpg',
    'MOSQUE': 'https://upload.wikimedia.org/wikipedia/commons/d/d6/Site_of_former_mosque_at_Bidadari_along_Upper_Serangoon_Road.jpg',
    'CLEARED': 'https://upload.wikimedia.org/wikipedia/commons/e/e8/Bidadari_cemetery.jpg',
    'CREST': 'https://upload.wikimedia.org/wikipedia/commons/e/e7/Crest_of_the_Singapore_Municipal_Commission_on_a_gatepost_of_the_former_Bidadari_Cemetery%2C_Bidadari_Garden%2C_Singapore_-_20121008-01.jpg',
    'SEAMEN': 'https://upload.wikimedia.org/wikipedia/commons/4/4a/British_Merchant_Seamen_memorial%2C_Bidadari_Garden%2C_Singapore_-_20121008-01.jpg',
    'TOWERS': 'https://upload.wikimedia.org/wikipedia/commons/7/77/Bidadari%2C_Singapore_20220501_103955.jpg',
    'FLATS': 'https://upload.wikimedia.org/wikipedia/commons/b/ba/Bidadari_HDB_flats_nearly_completed_20211207_134153.jpg',
    'CHEN': 'https://upload.wikimedia.org/wikipedia/commons/d/d3/Gravestone_of_Chen_Su_Lan%2C_Bidadari_Garden%2C_Singapore_-_20121008.jpg',
    'VASE': 'https://upload.wikimedia.org/wikipedia/commons/7/74/Bench_and_vase_sculptures%2C_Bidadari_Garden%2C_Singapore_-_20121008.jpg',
    'FIELD': 'https://upload.wikimedia.org/wikipedia/commons/d/d7/Bidadari_cemetery_1.jpg',
    'EXITA': 'https://upload.wikimedia.org/wikipedia/commons/9/9b/NE11_Woodleigh_MRT_Exit_A_20220301_184523.jpg',
    'PLATFORM': 'https://upload.wikimedia.org/wikipedia/commons/5/58/NE11_Woodleigh_MRT_platforms_20220215_190911.jpg',
}

CREDITS = {}

THUMBNAIL = [
    {"img": 'GATES', "pan": (0.5, 0.5)},
    {"img": 'POSTCARD', "pan": (0.5, 0.5)},
    {"img": 'TOWERS', "pan": (0.5, 0.5)},
    {"img": 'FLATS', "pan": (0.5, 0.5)},
]

_E = "ease-in-out"

SLIDES = [
    # 1 (s0) (4.88s)
    {"img": 'GATES', **{"type": "cover", "title": 'Bidadari: The Cemetery of Angels', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 2 (s1) (15.05s)
    {"img": 'GATES', **{"type": "cover", "title": '147,000 Dead', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 3 (s2) (4.85s)
    {"img": 'POSTCARD', **{"type": "cover", "title": 'Three Lives', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 4 (s3) (20.32s)
    {"img": 'POSTCARD', **{"type": "cover", "title": 'Opened 1908', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 5 (s4) (12.88s)
    {"img": 'MUSLIM', **{"type": "cover", "title": 'The First Muslim State Cemetery', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 6 (s5) (9.72s)
    {"img": 'AHMAD', **{"type": "cover", "title": 'The Famous Dead', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 7 (s6) (6.95s)
    {"img": 'BANYAN', **{"type": "cover", "title": 'The Last Burial, 1972', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 8 (s7) (17.10s)
    {"img": 'CLEARED', **{"type": "cover", "title": 'The Exhumation', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 9 (s8-9) (14.30s)
    {"img": 'FIELD', **{"type": "cover", "title": 'The Unclaimed, Scattered at Sea', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 10 (s10) (7.17s)
    {"img": 'GATES', **{"type": "cover", "title": 'The Gates Were Kept', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 11 (s11) (4.85s)
    {"img": 'SEAMEN', **{"type": "cover", "title": 'Stones, Not Remains', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 12 (s12) (14.70s)
    {"img": 'TOWERS', **{"type": "cover", "title": 'A Community in a Garden', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 13 (s13) (17.40s)
    {"img": 'PLATFORM', **{"type": "cover", "title": 'The Station That Waited', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 14 (s14) (19.40s)
    {"img": 'BANYAN', **{"type": "cover", "title": 'Alkaff Lake', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 15 (s15) (8.47s)
    {"img": 'FLATS', **{"type": "cover", "title": 'The Name Remains', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
]

SCHEDULE = [
    (0.0, 0), (4.875, 1), (19.925, 2),
    (24.775, 3), (45.1, 4), (57.975, 5),
    (67.7, 6), (74.65, 7), (91.75, 8),
    (106.05, 9), (113.225, 10), (118.075, 11),
    (132.775, 12), (150.175, 13), (169.575, 14),
]

TOTAL_DURATION = 178.05
TIMING_JSON = 'audio/bidadari-the-cemetery-of-angels-that-became-a-garden-town-short.timing.json'
BURN_CAPTIONS = True
AVATAR = {"ranges": [(0, 30), (-30, None)], "motion": True}
