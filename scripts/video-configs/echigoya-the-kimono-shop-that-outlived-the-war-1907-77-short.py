# Video config: Echigoya (Short, synopsis re-cut).
# Sentences picked from the full narration: 0, 1, 2, 4, 9, 12, 16, 22, 23, 28, 31, 32, 36, 41
# Every photo slide carries a title naming the location or object in the photograph (Chris, 2026-12-09).
WIDTH, HEIGHT = 1080, 1920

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
    {"img": "STD10", "type": "letterbox", "title": "Echigoya reopens, Coleman Street, 1955", "zoom": [1.0, 1.06, 1.12], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "MIDRD25", "type": "cover", "title": "Middle Road at Bencoolen Street", "zoom": [1.12, 1.06, 1.0], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "STD08", "type": "letterbox", "title": "Fukuda Kurahachi, Echigoya's manager", "zoom": [1.0, 1.06, 1.12], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "ST1925", "type": "letterbox", "title": "The Kimono Shop, 23 Middle Road, 1925", "zoom": [1.12, 1.06, 1.0], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "HYLAM", "type": "cover", "title": "Hylam Street, Little Japan", "zoom": [1.0, 1.06, 1.12], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "HYLAM", "type": "cover", "title": "Hylam Street, off Middle Road", "zoom": [1.12, 1.06, 1.0], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "STD08", "type": "letterbox", "title": "Fukuda Kurahachi in the Singapore Standard", "zoom": [1.0, 1.06, 1.12], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "STD08", "type": "letterbox", "title": "Fukuda Kurahachi, the manager", "zoom": [1.12, 1.06, 1.0], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "STD08", "type": "letterbox", "title": "Fukuda Kurahachi, Singapore Standard, 1955", "zoom": [1.0, 1.06, 1.12], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "STD10", "type": "letterbox", "title": "The reopening, 28 Coleman Street, 1955", "zoom": [1.12, 1.06, 1.0], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "STD10", "type": "letterbox", "title": "Consul-General Ninomiya opens Echigoya", "zoom": [1.0, 1.06, 1.12], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "ST1955", "type": "letterbox", "title": "Echigoya's Grand Opening, 1955", "zoom": [1.12, 1.06, 1.0], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "MIDRD", "type": "cover", "title": "Middle Road today", "zoom": [1.0, 1.06, 1.12], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "ST1925", "type": "letterbox", "title": "The Kimono Shop, Middle Road, 1925", "zoom": [1.12, 1.06, 1.0], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
]

SCHEDULE = [
    (0.0, 0),
    (6.975, 1),
    (22.05, 2),
    (34.825, 3),
    (47.75, 4),
    (63.425, 5),
    (72.7, 6),
    (82.775, 7),
    (90.6, 8),
    (107.8, 9),
    (114.7, 10),
    (131.525, 11),
    (136.925, 12),
    (148.9, 13),
]
TOTAL_DURATION = 165.175
TIMING_JSON = "audio/echigoya-the-kimono-shop-that-outlived-the-war-1907-77-short.timing.json"

BURN_CAPTIONS = True
CAPTION_FONT_RATIO = 0.032
CAPTION_MAX_WIDTH_FRAC = 0.86
CAPTION_Y_FRAC = 0.70

THUMBNAIL = [
    {"img": "STD10", "type": "cover", "pan": (0.65, 0.12)},
    {"img": "ST1925", "type": "cover", "pan": (0.5, 0.92)},
    {"img": "MIDRD25", "type": "cover", "pan": (0.5, 0.5)},
    {"img": "HYLAM", "type": "cover", "pan": (0.5, 0.5)},
]
