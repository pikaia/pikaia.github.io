# Video config: Echigoya - The Kimono Shop That Outlived the War, 1907-1977 (main video).
# Eight-image pool (post + gallery), URL set asserted equal to the finished post + gallery at generation.
# Every photo slide carries a title naming the location or object in the photograph (Chris, 2026-12-09).
# Newspaper pages letterbox (whole page, never cropped); street photographs cover.
IMAGES = {
    "STD10": "/assets/images/singapore-standard-1955-11-10-page-10.jpg",
    "STD08": "/assets/images/singapore-standard-1955-11-08-page-10.jpg",
    "ST1925": "/assets/images/straits-times-1925-12-11-page-7.jpg",
    "ST1928": "/assets/images/straits-times-1928-03-26-page-7.jpg",
    "ST1955": "/assets/images/straits-times-1955-11-09-page-5.jpg",
    "MIDRD25": "https://upload.wikimedia.org/wikipedia/commons/thumb/2/23/Middle_Road%2C_Singapore_-_Junction_with_Bencoolen_Street%2C_eastwards_-_RSKY_20250315.jpg/1280px-Middle_Road%2C_Singapore_-_Junction_with_Bencoolen_Street%2C_eastwards_-_RSKY_20250315.jpg",
    "HYLAM": "https://upload.wikimedia.org/wikipedia/commons/4/4a/Hylam_Street-Singapore.jpg",
    "MIDRD": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/6e/Middle_Road%2C_Singapore.JPG/1280px-Middle_Road%2C_Singapore.JPG",
}

SLIDES = [
    # 1 (s0-1) (22.05s)
    {"img": 'STD10', **{"type": "letterbox", "title": "Echigoya's reopening, 28 Coleman Street, 1955", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 2 (s2-3) (16.02s)
    {"img": 'STD08', **{"type": "letterbox", "title": 'Fukuda Kurahachi in the Singapore Standard, 1955', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 3 (s4-5) (23.05s)
    {"img": 'ST1925', **{"type": "letterbox", "title": "Echigoya's Kimono Shop, 23 Middle Road, 1925", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 4 (s6-7) (19.85s)
    {"img": 'MIDRD25', **{"type": "cover", "title": 'Middle Road at Bencoolen Street, 2025', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 5 (s8-8) (14.28s)
    {"img": 'ST1925', **{"type": "letterbox", "title": "Echigoya's advertisement, The Straits Times, 1925", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 6 (s9-10) (21.05s)
    {"img": 'HYLAM', **{"type": "cover", "title": 'Hylam Street, Little Japan', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 7 (s11-11) (8.72s)
    {"img": 'ST1925', **{"type": "letterbox", "title": "Echigoya's Kimono Shop sale, 1925", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 8 (s12-12) (9.28s)
    {"img": 'HYLAM', **{"type": "cover", "title": 'Hylam Street, off Middle Road', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 9 (s13-13) (22.57s)
    {"img": 'ST1925', **{"type": "letterbox", "title": 'The Kimono Shop, Middle Road, 1925', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 10 (s14-15) (22.62s)
    {"img": 'ST1928', **{"type": "letterbox", "title": "Echigoya's removal notice, 164 Middle Road, 1928", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 11 (s16-17) (15.65s)
    {"img": 'STD08', **{"type": "letterbox", "title": "Fukuda Kurahachi, Echigoya's manager", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 12 (s18-19) (24.98s)
    {"img": 'ST1928', **{"type": "letterbox", "title": "Echigoya's notice of removal, The Straits Times, 1928", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 13 (s20-22) (22.25s)
    {"img": 'STD08', **{"type": "letterbox", "title": 'Fukuda Kurahachi in the Singapore Standard, 1955', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 14 (s23-24) (25.05s)
    {"img": 'ST1955', **{"type": "letterbox", "title": "Echigoya's Grand Opening advertisement, 1955", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 15 (s25-26) (22.77s)
    {"img": 'ST1955', **{"type": "letterbox", "title": 'The Grand Opening advertisement, Coleman Street, 1955', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 16 (s27-28) (20.83s)
    {"img": 'STD10', **{"type": "letterbox", "title": "Echigoya's reopening, Coleman Street, 1955", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 17 (s29-30) (25.30s)
    {"img": 'STD10', **{"type": "letterbox", "title": 'The reopening at 28 Coleman Street, 1955', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 18 (s31-32) (22.23s)
    {"img": 'STD10', **{"type": "letterbox", "title": 'Consul-General Ninomiya opens Echigoya, 1955', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 19 (s33-34) (20.80s)
    {"img": 'MIDRD', **{"type": "cover", "title": 'Middle Road today', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 20 (s35-36) (18.95s)
    {"img": 'MIDRD25', **{"type": "cover", "title": 'Middle Road at Bencoolen Street, 2025', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 21 (s37-38) (13.95s)
    {"img": 'MIDRD25', **{"type": "cover", "title": 'Middle Road, Singapore, today', "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
    # 22 (s39-39) (18.62s)
    {"img": 'STD08', **{"type": "letterbox", "title": 'Fukuda Kurahachi in the Singapore Standard, 1955', "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5]]*3}},
    # 23 (s40-41) (23.10s)
    {"img": 'ST1925', **{"type": "letterbox", "title": "Echigoya's Kimono Shop, 23 Middle Road, 1925", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5]]*3}},
]

SCHEDULE = [
    (0.0, 0),
    (22.05, 1),
    (38.075, 2),
    (61.125, 3),
    (80.975, 4),
    (95.25, 5),
    (116.3, 6),
    (125.025, 7),
    (134.3, 8),
    (156.875, 9),
    (179.5, 10),
    (195.15, 11),
    (220.125, 12),
    (242.375, 13),
    (267.425, 14),
    (290.2, 15),
    (311.025, 16),
    (336.325, 17),
    (358.55, 18),
    (379.35, 19),
    (398.3, 20),
    (412.25, 21),
    (430.875, 22),
]
TOTAL_DURATION = 453.975
TIMING_JSON = "audio/echigoya-the-kimono-shop-that-outlived-the-war-1907-77.timing.json"

AVATAR = {
    "ranges": [(0, 30), (-30, None)],
    "corner": "bottom-right",
    "size": 0.20,
    "margin": 0.03,
    "fade": 0.3,
    "style": "cartoon",
}

THUMBNAIL = [
    {"img": "STD10", "type": "cover", "pan": (0.65, 0.12)},
    {"img": "ST1925", "type": "cover", "pan": (0.5, 0.92)},
    {"img": "MIDRD25", "type": "cover", "pan": (0.5, 0.5)},
    {"img": "HYLAM", "type": "cover", "pan": (0.5, 0.5)},
]
