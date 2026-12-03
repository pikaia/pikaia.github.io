"""Lim Bo Seng: The Biscuit Maker Who Became a Resistance Leader - full video config.

Pool: the 18 images of the finished post + gallery (set asserted equal at generation). Named-place audit: the Xu Beihong sentence rides on his portrait of Lim Loh; the Batu Gajah sentences ride on the town's streets, never a person's photo; the Elizabeth Choy contrast rides on Lim's own portrait, not on Choy's places; the MacRitchie sentences ride on the reservoir and its trail; the Syonan Jinja sentence rides on the Divine Bridge remains themselves; the pagoda's description rides on the memorial's own photographs. 37 slides, 679.65s."""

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
    # 1 (s0-1) (20.35s)
    {"img": 'MEMORIAL', **{"type": "cover", "title": 'The biscuit maker who resisted', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 2 (s2-3) (25.55s)
    {"img": 'MEMORIAL3', **{"type": "cover", "title": 'Not a soldier by trade', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 3 (s4-5) (12.05s)
    {"img": 'PORTRAIT', **{"type": "cover", "title": 'He gave them nobody', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.32]]*3}},
    # 4 (s6-8) (23.77s)
    {"img": 'MEMORIAL2', **{"type": "cover", "title": 'Not Lim Boon Keng', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 5 (s9-10) (24.75s)
    {"img": 'FATHER', **{"type": "cover", "title": "The contractor's son", "zoom": [1.0, 1.06, 1.12], "pan": [[0.55, 0.05]]*3}},
    # 6 (s11) (7.12s)
    {"img": 'FATHER', **{"type": "cover", "title": 'Xu Beihong painted him', "zoom": [1.12, 1.06, 1.0], "pan": [[0.55, 0.05]]*3}},
    # 7 (s12-13) (21.57s)
    {"img": 'PORTRAIT', **{"type": "cover", "title": 'Raffles Institution, then Hong Kong', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.32]]*3}},
    # 8 (s14-15) (24.65s)
    {"img": 'PORTRAIT', **{"type": "cover", "title": 'The Hock Ann biscuit factory', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.32]]*3}},
    # 9 (s16) (20.12s)
    {"img": 'PORTRAIT', **{"type": "cover", "title": 'A prominent young merchant', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.32]]*3}},
    # 10 (s17-18) (22.12s)
    {"img": 'RELIEF', **{"type": "cover", "title": 'The other life of Tan Choon Lim', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 11 (s19) (7.88s)
    {"img": 'RELIEF', **{"type": "cover", "title": 'An alias, for prudence', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 12 (s20) (23.98s)
    {"img": 'RELIEF', **{"type": "cover", "title": 'The Bukit Besi walkout, 1938', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 13 (s21-22) (18.73s)
    {"img": 'RELIEF', **{"type": "cover", "title": 'Relief shading into resistance', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 14 (s23) (4.08s)
    {"img": 'TRAINING', **{"type": "cover", "title": 'The double life ended', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.42]]*3}},
    # 15 (s24) (26.27s)
    {"img": 'TRAINING', **{"type": "cover", "title": 'Ten thousand men', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.42]]*3}},
    # 16 (s25-26) (19.93s)
    {"img": 'TRAINING', **{"type": "cover", "title": 'A sampan out, 11 February 1942', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.42]]*3}},
    # 17 (s27) (12.45s)
    {"img": 'PORTRAIT', **{"type": "cover", "title": 'He left his wife behind', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.32]]*3}},
    # 18 (s28-29) (25.05s)
    {"img": 'TRAINING', **{"type": "cover", "title": 'Force 136, Khadakvasla', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.42]]*3}},
    # 19 (s30-31) (22.18s)
    {"img": 'TRAINING', **{"type": "cover", "title": 'Chongqing, and Gustavus', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.42]]*3}},
    # 20 (s32) (23.32s)
    {"img": 'MEMORIAL2', **{"type": "cover", "title": 'Back by submarine', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 21 (s33-34) (23.90s)
    {"img": 'STRAIGHT', **{"type": "cover", "title": 'The Blantan Agreement', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 22 (s35) (10.65s)
    {"img": 'MEMORIAL2', **{"type": "cover", "title": 'The hinge between two armies', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 23 (s36-38) (25.88s)
    {"img": 'BATU', **{"type": "cover", "title": 'Batu Gajah prison', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 24 (s39-40) (20.55s)
    {"img": 'PORTRAIT', **{"type": "cover", "title": 'The same test as Elizabeth Choy', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.32]]*3}},
    # 25 (s41-43) (19.77s)
    {"img": 'BATU', **{"type": "cover", "title": 'He died naming nobody', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 26 (s44-45) (22.85s)
    {"img": 'LEADERS', **{"type": "cover", "title": 'Brought home, 1946', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 27 (s46-47) (12.38s)
    {"img": 'MACRITCHIE', **{"type": "cover", "title": 'The hill where he courted her', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 28 (s48) (17.88s)
    {"img": 'BRIDGE', **{"type": "cover", "title": 'Not Kranji: MacRitchie', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 29 (s49) (6.10s)
    {"img": 'TRAIL', **{"type": "cover", "title": 'Only half the remembering', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 30 (s50-51) (27.27s)
    {"img": 'IMPRESSION', **{"type": "cover", "title": 'The community paid: $50,000', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 31 (s52) (20.25s)
    {"img": 'MEMORIAL3', **{"type": "cover", "title": 'Ng Keng Siang, architect', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 32 (s53-54) (27.35s)
    {"img": 'MEMORIAL', **{"type": "cover", "title": 'Unveiled ten years to the day', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 33 (s55) (8.12s)
    {"img": 'FULLERTON', **{"type": "cover", "title": 'A national monument, 2010', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 34 (s56) (5.75s)
    {"img": 'RIVER', **{"type": "cover", "title": 'Two places of memory', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 35 (s57) (7.92s)
    {"img": 'BOATS', **{"type": "cover", "title": 'The tomb above MacRitchie', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 36 (s58) (15.75s)
    {"img": 'RIVER', **{"type": "cover", "title": 'The pagoda at the Esplanade', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 37 (s59) (15.35s)
    {"img": 'MEMORIAL', **{"type": "cover", "title": 'He kept his silence', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
]

SCHEDULE = [
    (0, 0), (20.35, 1), (45.9, 2),
    (57.95, 3), (81.725, 4), (106.475, 5),
    (113.6, 6), (135.175, 7), (159.825, 8),
    (179.95, 9), (202.075, 10), (209.95, 11),
    (233.925, 12), (252.65, 13), (256.725, 14),
    (283, 15), (302.925, 16), (315.375, 17),
    (340.425, 18), (362.6, 19), (385.925, 20),
    (409.825, 21), (420.475, 22), (446.35, 23),
    (466.9, 24), (486.675, 25), (509.525, 26),
    (521.9, 27), (539.775, 28), (545.875, 29),
    (573.15, 30), (593.4, 31), (620.75, 32),
    (628.875, 33), (634.625, 34), (642.55, 35),
    (658.3, 36),
]

TOTAL_DURATION = 673.65
TIMING_JSON = 'audio/lim-bo-seng-the-biscuit-maker-who-became-a-resistance-leader.timing.json'
AVATAR = {"ranges": [(0, 30), (-30, None)], "motion": True}
