"""Bidadari: The Cemetery of Angels That Became a Garden Town - full video config.

Pool: the 16 images of the finished post + gallery (set asserted equal at generation). Named-place audit: Ahmad bin Ibrahim's sentences ride on his own retained gravestone; the Song Ong Siang and mutiny sentences ride on the 1930s gates postcard, never on another person's stone; the merchant seamen plaque sentence rides on the seamen memorial; the Woodleigh sentences ride on the station's own platforms; the Alkaff Lake sentences ride on the retained-tree frames, no lake photograph existing. 30 slides, 580.6s."""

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
    # 1 (s0-1) (12.40s)
    {"img": 'GATES', **{"type": "cover", "title": 'Bidadari, the cemetery of angels', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 2 (s2-4) (29.77s)
    {"img": 'POSTCARD', **{"type": "cover", "title": "147,000 of the city's dead", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 3 (s5-6) (22.27s)
    {"img": 'GATES', **{"type": "cover", "title": "An angel's name", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 4 (s7-8) (28.05s)
    {"img": 'VASE', **{"type": "cover", "title": "The sultan's house", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 5 (s9-10) (8.50s)
    {"img": 'BANYAN', **{"type": "cover", "title": 'The house demolished, 1915', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 6 (s11-13) (21.02s)
    {"img": 'CREST', **{"type": "cover", "title": 'The old cemetery flooded', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 7 (s14) (20.32s)
    {"img": 'POSTCARD', **{"type": "cover", "title": 'Consecrated 1907, opened 1908', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 8 (s15-16) (17.67s)
    {"img": 'MUSLIM', **{"type": "cover", "title": 'Four faiths on one hill', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 9 (s17-19) (29.23s)
    {"img": 'MUSLIM', **{"type": "cover", "title": 'The first Muslim state cemetery', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 10 (s20-23) (29.88s)
    {"img": 'AHMAD', **{"type": "cover", "title": 'The famous dead', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 11 (s24) (15.40s)
    {"img": 'POSTCARD', **{"type": "cover", "title": 'A gun carriage for Song Ong Siang', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 12 (s25-26) (22.20s)
    {"img": 'SEAMEN', **{"type": "cover", "title": 'The military graves go to Kranji', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 13 (s27-28) (24.25s)
    {"img": 'BANYAN', **{"type": "cover", "title": 'The last burial, 1972', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 14 (s29-30) (19.52s)
    {"img": 'FIELD', **{"type": "cover", "title": "The city's furnace next door", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 15 (s31-32) (13.50s)
    {"img": 'CLEARED', **{"type": "cover", "title": 'The end came in stages', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 16 (s33) (17.10s)
    {"img": 'FIELD', **{"type": "cover", "title": 'The full exhumation, 2001', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 17 (s34-35) (26.20s)
    {"img": 'CLEARED', **{"type": "cover", "title": '126,000 graves in two phases', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 18 (s36-38) (24.48s)
    {"img": 'MOSQUE', **{"type": "cover", "title": 'The unclaimed majority', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 19 (s39) (8.70s)
    {"img": 'CLEARED', **{"type": "cover", "title": 'Grass, paths and trees', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 20 (s40-42) (20.48s)
    {"img": 'GATES', **{"type": "cover", "title": 'What was kept', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 21 (s43-45) (26.12s)
    {"img": 'SEAMEN', **{"type": "cover", "title": 'Stones, not remains', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 22 (s46) (14.82s)
    {"img": 'CREST', **{"type": "cover", "title": 'The garden closes, 2019', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 23 (s47) (10.10s)
    {"img": 'CHEN', **{"type": "cover", "title": 'One cemetery survives whole', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 24 (s48) (14.70s)
    {"img": 'TOWERS', **{"type": "cover", "title": 'A community in a garden', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 25 (s49) (17.82s)
    {"img": 'FLATS', **{"type": "cover", "title": '8,872 flats', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 26 (s50) (17.40s)
    {"img": 'PLATFORM', **{"type": "cover", "title": 'The station that waited', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 27 (s51) (19.75s)
    {"img": 'TOWERS', **{"type": "cover", "title": 'Bidadari Park, 2024', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 28 (s52-53) (26.75s)
    {"img": 'BANYAN', **{"type": "cover", "title": 'The Rain Tree island', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 29 (s54-55) (18.00s)
    {"img": 'FLATS', **{"type": "cover", "title": 'The name remains', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 30 (s56) (4.20s)
    {"img": 'EXITA', **{"type": "cover", "title": 'More photos: Bidadari', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
]

SCHEDULE = [
    (0.0, 0), (12.4, 1), (42.175, 2),
    (64.45, 3), (92.5, 4), (101.0, 5),
    (122.025, 6), (142.35, 7), (160.025, 8),
    (189.25, 9), (219.125, 10), (234.525, 11),
    (256.725, 12), (280.975, 13), (300.5, 14),
    (314.0, 15), (331.1, 16), (357.3, 17),
    (381.775, 18), (390.475, 19), (410.95, 20),
    (437.075, 21), (451.9, 22), (462.0, 23),
    (476.7, 24), (494.525, 25), (511.925, 26),
    (531.675, 27), (558.425, 28), (576.425, 29),
]

TOTAL_DURATION = 580.625
TIMING_JSON = 'audio/bidadari-the-cemetery-of-angels-that-became-a-garden-town.timing.json'
AVATAR = {"ranges": [(0, 30), (-30, None)], "motion": True}
