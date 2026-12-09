# Video config: First Currents - Trams, Docks and the Mackenzie Road Power Station, 1897-1906 (main video).
# Thirteen-image pool (post + gallery), URL set asserted equal to the finished post + gallery at generation.
# Every photo slide carries a title (Chris, 2026-12-08). The 1905 tram map letterboxes; the portrait Geylang tram letterboxes; everything else covers.
IMAGES = {
    "CECIL": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/84/KITLV_-_79924_-_Kleingrothe%2C_C.J._-_Medan_-_Cecil_Street%2C_Singapore_-_circa_1910.tif/1280px-KITLV_-_79924_-_Kleingrothe%2C_C.J._-_Medan_-_Cecil_Street%2C_Singapore_-_circa_1910.tif.jpg",
    "TPROAD": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/6a/KITLV_-_79925_-_Kleingrothe%2C_C.J._-_Medan_-_Tanjong_Pagar_Road_in_Singapore_-_circa_1910.tif/1280px-KITLV_-_79925_-_Kleingrothe%2C_C.J._-_Medan_-_Tanjong_Pagar_Road_in_Singapore_-_circa_1910.tif.jpg",
    "HARBOUR": "https://upload.wikimedia.org/wikipedia/commons/thumb/a/a0/KITLV_-_79886_-_Kleingrothe%2C_C.J._-_Medan_-_Tanjong_Pagar%2C_harbor_in_Singapore_-_circa_1910.tif/1280px-KITLV_-_79886_-_Kleingrothe%2C_C.J._-_Medan_-_Tanjong_Pagar%2C_harbor_in_Singapore_-_circa_1910.tif.jpg",
    "NEWHARB": "https://upload.wikimedia.org/wikipedia/commons/3/37/Gezicht_op_de_nieuwe_haven_van_Singapore_met_dok_View_of_New_Harbour_Dock._%28titel_op_object%29%2C_RP-F-F01104-Y.jpg",
    "ROAD01": "https://upload.wikimedia.org/wikipedia/commons/a/a8/Singapore._Road_to_Tanjong_Pagar_%28NYPL_Hades-2359714-4044479%29.jpg",
    "TRAM05": "https://upload.wikimedia.org/wikipedia/commons/d/d6/Singapore_Tram_about_1905.png",
    "SERANG": "https://upload.wikimedia.org/wikipedia/commons/6/6e/Electric_Tram_Singapore_about_1910.png",
    "MAP05": "https://upload.wikimedia.org/wikipedia/commons/d/d3/Tram_Map_Singapore_1905.jpg",
    "TANKRD": "https://upload.wikimedia.org/wikipedia/commons/8/8c/Tramway_in_front_of_Tank_Road_Station%2C_Singapore%2C_1906_or_later.jpg",
    "STEAM": "https://upload.wikimedia.org/wikipedia/commons/b/bd/Singapore_steam_tram.jpg",
    "GEYLANG": "https://upload.wikimedia.org/wikipedia/commons/c/cf/Singapore_tram%2C_Gaylang%2C_ca._1907.jpg",
    "THIRD": "https://upload.wikimedia.org/wikipedia/commons/a/a8/Singapore_tram%2C_3rd_class.jpg",
    "NO41": "https://upload.wikimedia.org/wikipedia/commons/4/4a/Singapore_tram_number_41%2C_1925.jpg",
}

SLIDES = [
    # 1 (s0-1) (14.45s)
    {"img": 'CECIL', **{"type": "cover", "title": 'First currents', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 2 (s2-3) (13.64s)
    {"img": 'HARBOUR', **{"type": "cover", "title": 'A harbour that stopped at sunset', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 3 (s4-4) (14.28s)
    {"img": 'CECIL', **{"type": "cover", "title": 'The pieces join up', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 4 (s5-6) (18.28s)
    {"img": 'NEWHARB', **{"type": "cover", "title": 'One lamp at the docks', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 5 (s7-9) (16.01s)
    {"img": 'ROAD01', **{"type": "cover", "title": 'Private light only', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 6 (s10-11) (18.98s)
    {"img": 'NEWHARB', **{"type": "cover", "title": 'The harbour doubles its day', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 7 (s12-13) (26.45s)
    {"img": 'HARBOUR', **{"type": "cover", "title": 'Electric light, lately added', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 8 (s14-14) (6.12s)
    {"img": 'ROAD01', **{"type": "cover", "title": 'Longer days before brighter homes', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 9 (s15-17) (24.0s)
    {"img": 'STEAM', **{"type": "cover", "title": 'Electric traction was first a stunt', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 10 (s18-19) (18.65s)
    {"img": 'STEAM', **{"type": "cover", "title": 'The steam trams', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 11 (s20-21) (19.65s)
    {"img": 'TPROAD', **{"type": "cover", "title": 'Auctioned to the dock company', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 12 (s22-23) (15.63s)
    {"img": 'TRAM05', **{"type": "cover", "title": 'London money', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 13 (s24-24) (16.2s)
    {"img": 'TPROAD', **{"type": "cover", "title": 'A power station on Mackenzie Road', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 14 (s25-26) (16.84s)
    {"img": 'MAP05', **{"type": "letterbox", "title": 'The takeover and the trial run', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 15 (s27-28) (15.33s)
    {"img": 'TRAM05', **{"type": "cover", "title": '24 July 1905', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 16 (s29-29) (14.05s)
    {"img": 'MAP05', **{"type": "letterbox", "title": 'Six lines', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 17 (s30-31) (20.05s)
    {"img": 'SERANG', **{"type": "cover", "title": 'Fifty cars — and freight', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 18 (s32-33) (14.3s)
    {"img": 'CECIL', **{"type": "cover", "title": 'The fares were the problem', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 19 (s34-34) (11.75s)
    {"img": 'SERANG', **{"type": "cover", "title": 'Tram-wrecking and boycotts', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 20 (s35-36) (18.45s)
    {"img": 'GEYLANG', **{"type": "letterbox", "title": 'Three cents a section', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 21 (s37-38) (21.48s)
    {"img": 'CECIL', **{"type": "cover", "title": 'Surplus current for the town', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 22 (s39-40) (16.1s)
    {"img": 'TPROAD', **{"type": "cover", "title": 'The town switches on, 1906', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 23 (s41-42) (13.97s)
    {"img": 'HARBOUR', **{"type": "cover", "title": 'Who built it?', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 24 (s43-44) (23.38s)
    {"img": 'NEWHARB', **{"type": "cover", "title": 'Under construction in 1904', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 25 (s45-46) (22.49s)
    {"img": 'MAP05', **{"type": "letterbox", "title": 'Two stories merged into one', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 26 (s47-47) (11.85s)
    {"img": 'CECIL', **{"type": "cover", "title": 'The first public-supply station', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 27 (s48-49) (19.25s)
    {"img": 'TPROAD', **{"type": "cover", "title": 'Worked hard, then superseded', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 28 (s50-51) (22.9s)
    {"img": 'HARBOUR', **{"type": "cover", "title": 'Gone by the end of 1927', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 29 (s52-54) (21.32s)
    {"img": 'ROAD01', **{"type": "cover", "title": 'Nothing stands today', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 30 (s55-55) (9.88s)
    {"img": 'CECIL', **{"type": "cover", "title": 'What survives is paper', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 31 (s56-58) (21.18s)
    {"img": 'SERANG', **{"type": "cover", "title": "Somebody's surplus current", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
]

SCHEDULE = [
    (0.0, 0),
    (14.45, 1),
    (28.1, 2),
    (42.375, 3),
    (60.65, 4),
    (76.65, 5),
    (95.625, 6),
    (122.075, 7),
    (128.2, 8),
    (152.2, 9),
    (170.85, 10),
    (190.5, 11),
    (206.125, 12),
    (222.325, 13),
    (239.175, 14),
    (254.5, 15),
    (268.55, 16),
    (288.6, 17),
    (302.9, 18),
    (314.65, 19),
    (333.1, 20),
    (354.575, 21),
    (370.675, 22),
    (384.65, 23),
    (408.025, 24),
    (430.525, 25),
    (442.375, 26),
    (461.625, 27),
    (484.525, 28),
    (505.85, 29),
    (515.725, 30),
]
TOTAL_DURATION = 536.9
TIMING_JSON = "audio/first-currents-trams-docks-and-the-mackenzie-road-power-station-1897-1906.timing.json"

AVATAR = {
    "ranges": [(0, 30), (-30, None)],
    "corner": "bottom-right",
    "size": 0.20,
    "margin": 0.03,
    "fade": 0.3,
    "style": "cartoon",
}

THUMBNAIL = [
    {"img": "CECIL", "type": "cover", "pan": (0.5, 0.5)},
    {"img": "TPROAD", "type": "cover", "pan": (0.5, 0.5)},
    {"img": "SERANG", "type": "cover", "pan": (0.5, 0.5)},
    {"img": "NEWHARB", "type": "cover", "pan": (0.5, 0.5)},
]
