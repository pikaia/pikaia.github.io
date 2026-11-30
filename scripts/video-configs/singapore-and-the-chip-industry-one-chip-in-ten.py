"""Singapore and the Chip Industry: One Chip in Ten - full video config.

Pool: the 20 images of the finished post + gallery (set asserted equal at
generation). Named-place audit: SSMC sentences sit under the SSMC lobby;
Rollei sentences under the Rollei badge; ST/Ang Mo Kio under ST's cleanroom
film; Silicon Box under its Tampines plant; Fairchild's 1969 sentence under
the 1969 Fairchild die. Company sentences with no cleared photo of their own
(Chartered, Micron, UMC, Infineon, VSMC) ride on generic process or
R&D-landscape frames, never on another named company's plant. The Jurong
panorama (7:1) is letterboxed. 59 slides, 907.650s.
"""

IMAGES = {
    "SSMC": "https://upload.wikimedia.org/wikipedia/commons/1/1d/SSMC_Lobby.jpg",
    "JURONG64": "https://upload.wikimedia.org/wikipedia/commons/0/04/Signs_pointing_to_Jurong_Industrial_Estate_in_Singapore_June_1964.jpg",
    "SETRON": "https://upload.wikimedia.org/wikipedia/commons/3/38/Setron_TV_Set.jpg",
    "ROLLEI": "https://upload.wikimedia.org/wikipedia/commons/d/d7/Rollei_35T_Singapore_back.jpg",
    "STSTILL": "https://upload.wikimedia.org/wikipedia/commons/d/d1/How_ST_designs_and_manufactures_semiconductor_devices_-_screenshot_1.png",
    "WAFER200": "https://upload.wikimedia.org/wikipedia/commons/5/55/200mm_Si_Wafer.png",
    "JURONGPANO": "https://upload.wikimedia.org/wikipedia/commons/e/ee/Jurong_Industrial_Estate_and_Jurong_Island%2C_panorama%2C_Nov_06.jpg",
    "SILICONBOX": "https://upload.wikimedia.org/wikipedia/commons/5/57/Silicon-box-singapore-tampines.jpg",
    "GPUDIE": "https://upload.wikimedia.org/wikipedia/commons/1/18/Nvidia%4012nm%40Turing%40TU104%40GeForce_RTX_2080%40S_TAIWAN_1841A1_PKYN44.000_TU104-400-A1_DSC06154-DSC06272_-_ZS-retouched_%2850914918427%29.jpg",
    "SILICONBOXRD": "https://upload.wikimedia.org/wikipedia/commons/c/cc/Silicon_Box%27s_Tampines_Factory_-_Exterior_View_From_Road.jpg",
    "TOAPAYOH": "https://upload.wikimedia.org/wikipedia/commons/6/6d/Toa_Payoh_Industrial_Park_2014.jpg",
    "JURONGISLE": "https://upload.wikimedia.org/wikipedia/commons/a/a8/Jurong_Island%2C_Singapore_-_20110227-01.jpg",
    "SCIPARK2": "https://upload.wikimedia.org/wikipedia/commons/0/00/Singapore_Science_Park_II%2C_Nov_06.JPG",
    "SCIPARK1": "https://upload.wikimedia.org/wikipedia/commons/9/9d/Singapore_Science_Park_One_%282025%29_-_img_01.jpg",
    "FUSION": "https://upload.wikimedia.org/wikipedia/commons/2/20/Fusionopolis-onenorth-BuonaVista-Singapore-20090219.jpg",
    "CLEANROOM": "https://upload.wikimedia.org/wikipedia/commons/5/50/Clean_room.jpg",
    "LADDER": "https://upload.wikimedia.org/wikipedia/commons/6/66/Wafers_from_2_to_8_Inches_01.jpg",
    "INGOT": "https://upload.wikimedia.org/wikipedia/commons/6/6a/Monocrystalline_silicon_ingot.jpg",
    "SPINCOAT": "https://upload.wikimedia.org/wikipedia/commons/5/5d/Photoresist_spin_coating.jpg",
    "FAIRDIE": "https://upload.wikimedia.org/wikipedia/commons/c/cf/Fairchild_uA741_opamp_6920.jpg",
}

CREDITS = {}

THUMBNAIL = [
    {"img": "SSMC", "pan": (0.5, 0.5)},
    {"img": "JURONG64", "pan": (0.5, 0.5)},
    {"img": "ROLLEI", "pan": (0.5, 0.5)},
    {"img": "SILICONBOX", "pan": (0.5, 0.5)},
]

_E = "ease-in-out"

SLIDES = [
    # 1 (s0) (4.22s)
    {"img": "SSMC", **{"type": "cover", "title": "SSMC's wafer fab, Pasir Ris", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 2 (s1-2) (21.20s)
    {"img": "JURONGPANO", **{"type": "letterbox", "title": "The industry on the coast", "zoom": [1.0, 1.03, 1.06], "pan": [[0.5, 0.5]]*3, "ease": "linear"}},
    # 3 (s3) (19.15s)
    {"img": "LADDER", **{"type": "cover", "title": "Sixty years of chip generations", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 4 (s4-5) (18.92s)
    {"img": "JURONG64", **{"type": "cover", "title": "Jurong Industrial Estate, 1964", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 5 (s6) (9.12s)
    {"img": "FAIRDIE", **{"type": "cover", "title": "A Fairchild chip of 1969", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 6 (s7) (4.33s)
    {"img": "TOAPAYOH", **{"type": "cover", "title": "Toa Payoh Industrial Park", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 7 (s8) (10.38s)
    {"img": "JURONGISLE", **{"type": "cover", "title": "Jurong Island, 2011", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 8 (s9-10) (28.77s)
    {"img": "CLEANROOM", **{"type": "cover", "title": "Inside a fab cleanroom", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 9 (s11) (5.50s)
    {"img": "INGOT", **{"type": "cover", "title": "A silicon ingot", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 10 (s12) (13.15s)
    {"img": "TOAPAYOH", **{"type": "cover", "title": "Toa Payoh Industrial Park", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 11 (s13) (7.95s)
    {"img": "STSTILL", **{"type": "cover", "title": "ST's own cleanroom film", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 12 (s14) (15.38s)
    {"img": "JURONG64", **{"type": "cover", "title": "Jurong Industrial Estate, 1964", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 13 (s15-16) (22.25s)
    {"img": "CLEANROOM", **{"type": "cover", "title": "Inside a fab cleanroom", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 14 (s17) (20.05s)
    {"img": "SETRON", **{"type": "cover", "title": "A Setron television", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 15 (s18) (13.35s)
    {"img": "JURONGISLE", **{"type": "cover", "title": "Jurong Island, 2011", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 16 (s19) (17.32s)
    {"img": "WAFER200", **{"type": "cover", "title": "A 200-millimetre wafer", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 17 (s20-21) (12.50s)
    {"img": "LADDER", **{"type": "cover", "title": "Wafers from 2 to 8 inches", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 18 (s22) (6.17s)
    {"img": "ROLLEI", **{"type": "cover", "title": "The Rollei Singapore badge", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 19 (s23) (15.22s)
    {"img": "ROLLEI", **{"type": "cover", "title": "The Rollei Singapore badge", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 20 (s24) (11.30s)
    {"img": "ROLLEI", **{"type": "cover", "title": "The Rollei Singapore badge", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 21 (s25) (14.20s)
    {"img": "ROLLEI", **{"type": "cover", "title": "The Rollei Singapore badge", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 22 (s26-27) (12.50s)
    {"img": "ROLLEI", **{"type": "cover", "title": "The Rollei Singapore badge", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 23 (s28) (14.07s)
    {"img": "JURONG64", **{"type": "cover", "title": "Jurong Industrial Estate, 1964", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 24 (s29-30) (24.68s)
    {"img": "STSTILL", **{"type": "cover", "title": "ST's own cleanroom film", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 25 (s31) (8.10s)
    {"img": "WAFER200", **{"type": "cover", "title": "A 200-millimetre wafer", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 26 (s32-33) (18.82s)
    {"img": "CLEANROOM", **{"type": "cover", "title": "Inside a fab cleanroom", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 27 (s34) (8.38s)
    {"img": "LADDER", **{"type": "cover", "title": "Wafers from 2 to 8 inches", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 28 (s35) (16.52s)
    {"img": "WAFER200", **{"type": "cover", "title": "A 200-millimetre wafer", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 29 (s36) (10.65s)
    {"img": "JURONGPANO", **{"type": "letterbox", "title": "The industry on the coast", "zoom": [1.0, 1.03, 1.06], "pan": [[0.5, 0.5]]*3, "ease": "linear"}},
    # 30 (s37-38) (22.25s)
    {"img": "CLEANROOM", **{"type": "cover", "title": "Inside a fab cleanroom", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 31 (s39-40) (15.30s)
    {"img": "LADDER", **{"type": "cover", "title": "Wafers from 2 to 8 inches", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 32 (s41) (23.70s)
    {"img": "SPINCOAT", **{"type": "cover", "title": "Coating a wafer with photoresist", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 33 (s42-43) (17.95s)
    {"img": "CLEANROOM", **{"type": "cover", "title": "Inside a fab cleanroom", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 34 (s44-45) (26.82s)
    {"img": "JURONGISLE", **{"type": "cover", "title": "Jurong Island, 2011", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 35 (s46-47-48-49) (24.45s)
    {"img": "JURONGPANO", **{"type": "letterbox", "title": "The industry on the coast", "zoom": [1.0, 1.03, 1.06], "pan": [[0.5, 0.5]]*3, "ease": "linear"}},
    # 36 (s50) (25.10s)
    {"img": "SSMC", **{"type": "cover", "title": "SSMC's wafer fab, Pasir Ris", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 37 (s51) (4.50s)
    {"img": "SSMC", **{"type": "cover", "title": "SSMC's wafer fab, Pasir Ris", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 38 (s52) (21.50s)
    {"img": "WAFER200", **{"type": "cover", "title": "A 200-millimetre wafer", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 39 (s53-54) (18.70s)
    {"img": "JURONGPANO", **{"type": "letterbox", "title": "The industry on the coast", "zoom": [1.0, 1.03, 1.06], "pan": [[0.5, 0.5]]*3, "ease": "linear"}},
    # 40 (s55-56) (19.50s)
    {"img": "INGOT", **{"type": "cover", "title": "A silicon ingot", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 41 (s57-58) (15.00s)
    {"img": "STSTILL", **{"type": "cover", "title": "ST's own cleanroom film", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 42 (s59) (12.62s)
    {"img": "CLEANROOM", **{"type": "cover", "title": "Inside a fab cleanroom", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 43 (s60) (19.38s)
    {"img": "SPINCOAT", **{"type": "cover", "title": "Coating a wafer with photoresist", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 44 (s61) (12.82s)
    {"img": "WAFER200", **{"type": "cover", "title": "A 200-millimetre wafer", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 45 (s62) (6.25s)
    {"img": "CLEANROOM", **{"type": "cover", "title": "Inside a fab cleanroom", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 46 (s63) (12.22s)
    {"img": "SCIPARK1", **{"type": "cover", "title": "Science Park One, 2025", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 47 (s64-65) (13.25s)
    {"img": "LADDER", **{"type": "cover", "title": "Wafers from 2 to 8 inches", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 48 (s66-67) (16.12s)
    {"img": "GPUDIE", **{"type": "cover", "title": "The die of an AI-era GPU", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 49 (s68) (7.33s)
    {"img": "SPINCOAT", **{"type": "cover", "title": "Coating a wafer with photoresist", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 50 (s69) (21.50s)
    {"img": "CLEANROOM", **{"type": "cover", "title": "Inside a fab cleanroom", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 51 (s70) (16.85s)
    {"img": "JURONGPANO", **{"type": "letterbox", "title": "The industry on the coast", "zoom": [1.0, 1.03, 1.06], "pan": [[0.5, 0.5]]*3, "ease": "linear"}},
    # 52 (s71) (17.98s)
    {"img": "SILICONBOX", **{"type": "cover", "title": "Silicon Box's Tampines plant", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 53 (s72) (18.77s)
    {"img": "SILICONBOXRD", **{"type": "cover", "title": "The Tampines fab park", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 54 (s73) (22.93s)
    {"img": "FUSION", **{"type": "cover", "title": "Fusionopolis, one-north", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 55 (s74-75) (9.12s)
    {"img": "GPUDIE", **{"type": "cover", "title": "The die of an AI-era GPU", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 56 (s76) (18.02s)
    {"img": "JURONGPANO", **{"type": "letterbox", "title": "The industry on the coast", "zoom": [1.0, 1.03, 1.06], "pan": [[0.5, 0.5]]*3, "ease": "linear"}},
    # 57 (s77-78) (14.45s)
    {"img": "SCIPARK2", **{"type": "cover", "title": "Science Park II, 2006", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 58 (s79) (17.45s)
    {"img": "SSMC", **{"type": "cover", "title": "SSMC's wafer fab, Pasir Ris", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 59 (s80) (11.62s)
    {"img": "SILICONBOX", **{"type": "cover", "title": "Silicon Box's Tampines plant", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
]

SCHEDULE = [
    (0, 0), (4.225, 1), (25.425, 2),
    (44.575, 3), (63.5, 4), (72.625, 5),
    (76.95, 6), (87.325, 7), (116.1, 8),
    (121.6, 9), (134.75, 10), (142.7, 11),
    (158.075, 12), (180.325, 13), (200.375, 14),
    (213.725, 15), (231.05, 16), (243.55, 17),
    (249.725, 18), (264.95, 19), (276.25, 20),
    (290.45, 21), (302.95, 22), (317.025, 23),
    (341.7, 24), (349.8, 25), (368.625, 26),
    (377, 27), (393.525, 28), (404.175, 29),
    (426.425, 30), (441.725, 31), (465.425, 32),
    (483.375, 33), (510.2, 34), (534.65, 35),
    (559.75, 36), (564.25, 37), (585.75, 38),
    (604.45, 39), (623.95, 40), (638.95, 41),
    (651.575, 42), (670.95, 43), (683.775, 44),
    (690.025, 45), (702.25, 46), (715.5, 47),
    (731.625, 48), (738.95, 49), (760.45, 50),
    (777.3, 51), (795.275, 52), (814.05, 53),
    (836.975, 54), (846.1, 55), (864.125, 56),
    (878.575, 57), (896.025, 58),
]

TOTAL_DURATION = 907.650
TIMING_JSON = "audio/singapore-and-the-chip-industry-one-chip-in-ten.timing.json"
AVATAR = {"ranges": [(0, 30), (-30, None)], "motion": True}
