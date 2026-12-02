"""Lim Bo Seng - Short (vertical) config. Pick [1, 3, 15, 28, 31, 34, 37, 41, 42, 45, 53, 54, 59] (173.025s of the full narration)."""

WIDTH, HEIGHT = 1080, 1920

IMAGES = {
    'MEMORIAL': 'https://upload.wikimedia.org/wikipedia/commons/5/5d/2016_Singapur%2C_Downtown_Core%2C_Memoria%C5%82_Lim_Bo_Senga_%2801%29.jpg',
    'FATHER': 'https://upload.wikimedia.org/wikipedia/commons/6/63/XuBeiHongLimLoh.jpg',
    'PORTRAIT': 'https://upload.wikimedia.org/wikipedia/commons/e/e7/LimBoSeng-1930s.jpg',
    'RELIEF': 'https://upload.wikimedia.org/wikipedia/commons/a/a6/Tan_Kah_Kee%2C_Lee_Kong_Chian%2C_and_Tan_Lark_Sye%2C_1946.png',
    'TRAINING': 'https://upload.wikimedia.org/wikipedia/commons/5/57/TanChongTee-LimBoSeng.jpg',
    'BATU': 'https://upload.wikimedia.org/wikipedia/commons/6/6d/Old_Batu_Gajah_1.jpg',
    'LEADERS': 'https://upload.wikimedia.org/wikipedia/commons/3/3c/Admiral_Mountbatten_and_Major_General_Messervy_with_Force_136_leaders_after_their_disbandment_in_Singapore%2C_1946.jpg',
    'MACRITCHIE': 'https://upload.wikimedia.org/wikipedia/commons/8/89/MacRitchie_Reservoir%2C_Singapore_%288310203559%29.jpg',
    'BRIDGE': 'https://upload.wikimedia.org/wikipedia/commons/a/ae/Remains_of_Divine_Bridge_leading_to_Synonan_Jinja_at_MacRitchie_Reservoir%2C_Singapore%2C_1_-_2022-07-02.jpg',
    'IMPRESSION': 'https://upload.wikimedia.org/wikipedia/commons/2/22/Artist%27s_impression_of_Lim_Bo_Seng_Memorial.png',
    'RIVER': 'https://upload.wikimedia.org/wikipedia/commons/7/7e/Singapore_River_-_Lim_Bo_Seng_memorial_park_IMG_9262.jpg',
    'MEMORIAL2': 'https://upload.wikimedia.org/wikipedia/commons/1/17/2016_Singapur%2C_Downtown_Core%2C_Memoria%C5%82_Lim_Bo_Senga_%2802%29.jpg',
    'MEMORIAL3': 'https://upload.wikimedia.org/wikipedia/commons/b/bd/2016_Singapur%2C_Downtown_Core%2C_Memoria%C5%82_Lim_Bo_Senga_%2803%29.jpg',
    'FULLERTON': 'https://upload.wikimedia.org/wikipedia/commons/d/d3/Lim_Bo_Seng_Memorial_View_from_Fullerton_Road_20130210.jpg',
    'STRAIGHT': 'https://upload.wikimedia.org/wikipedia/commons/f/ff/Lim_Bo_Seng_Memorial.JPG',
    'BOATS': 'https://upload.wikimedia.org/wikipedia/commons/d/d6/Boats_at_MacRitchie_Reservoir%2C_Singapore%2C_at_sunset_-_20121029.jpg',
    'TRAIL': 'https://upload.wikimedia.org/wikipedia/commons/7/77/MacRitchie_Nature_Trail%2C_Singapore.jpg',
    'MEMORIAL06': 'https://upload.wikimedia.org/wikipedia/commons/2/29/Lim_Bo_Seng_Memorial%2C_Aug_06.JPG',
}

CREDITS = {}

THUMBNAIL = [
    {"img": 'MEMORIAL', "pan": (0.5, 0.5)},
    {"img": 'PORTRAIT', "pan": (0.5, 0.32)},
    {"img": 'IMPRESSION', "pan": (0.5, 0.5)},
    {"img": 'RIVER', "pan": (0.5, 0.5)},
]

_E = "ease-in-out"

SLIDES = [
    # 1 (s0) (15.28s)
    {"img": 'MEMORIAL', **{"type": "cover", "title": 'One structure, one man', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 2 (s1) (21.50s)
    {"img": 'PORTRAIT', **{"type": "cover", "title": 'Biscuits, relief, ten thousand men', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 3 (s2) (16.45s)
    {"img": 'PORTRAIT', **{"type": "cover", "title": 'The Hock Ann biscuit factory', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 4 (s3) (16.07s)
    {"img": 'TRAINING', **{"type": "cover", "title": 'Force 136 found him in India', "zoom": [1.12, 1.06, 1.0], "pan": [[0.62, 0.5]]*3}},
    # 5 (s4) (3.58s)
    {"img": 'TRAINING', **{"type": "cover", "title": 'Operation Gustavus', "zoom": [1.0, 1.06, 1.12], "pan": [[0.62, 0.5]]*3}},
    # 6 (s5) (11.35s)
    {"img": 'MEMORIAL2', **{"type": "cover", "title": 'The Blantan Agreement, 1944', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 7 (s6) (9.93s)
    {"img": 'PORTRAIT', **{"type": "cover", "title": 'Betrayed, arrested in Perak', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 8 (s7) (6.35s)
    {"img": 'BATU', **{"type": "cover", "title": 'He shared his rations, and held', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 9 (s8) (10.75s)
    {"img": 'BATU', **{"type": "cover", "title": 'Died 29 June 1944, naming nobody', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 10 (s9) (19.07s)
    {"img": 'MACRITCHIE', **{"type": "cover", "title": 'Brought home to MacRitchie', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 11 (s10) (18.15s)
    {"img": 'MEMORIAL', **{"type": "cover", "title": 'Travertine, lions, four plaques', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 12 (s11) (9.20s)
    {"img": 'IMPRESSION', **{"type": "cover", "title": 'Unveiled ten years to the day', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 13 (s12) (15.35s)
    {"img": 'RIVER', **{"type": "cover", "title": 'He kept his silence to the end', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
]

SCHEDULE = [
    (0.0, 0), (15.275, 1), (36.775, 2),
    (53.225, 3), (69.3, 4), (72.875, 5),
    (84.225, 6), (94.15, 7), (100.5, 8),
    (111.25, 9), (130.325, 10), (148.475, 11),
    (157.675, 12),
]

TOTAL_DURATION = 173.025
TIMING_JSON = 'audio/lim-bo-seng-the-biscuit-maker-who-became-a-resistance-leader-short.timing.json'
BURN_CAPTIONS = True
AVATAR = {"ranges": [(0, 30), (-30, None)], "motion": True}
