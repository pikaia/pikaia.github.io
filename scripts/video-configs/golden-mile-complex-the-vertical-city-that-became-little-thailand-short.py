# Video config: Golden Mile Complex - The Vertical City That Became Little Thailand (Short, synopsis re-cut).
# Sentences picked from the full narration: 0, 1, 3, 13, 17, 34, 39, 48, 50, 54, 57, 60
# Vertical crops simulated before authoring: PROFILE pan_x 0.85 holds the
# star pillar, ENTRANCE 0.15 holds the star logo, THAI 0.4 and RESTORE
# 0.55 centre their subjects.
WIDTH, HEIGHT = 1080, 1920

IMAGES = {
    "HERO": "https://upload.wikimedia.org/wikipedia/commons/5/5a/Golden_Mile_Complex_5%2C_Aug_07.JPG",
    "PROFILE": "https://upload.wikimedia.org/wikipedia/commons/d/d6/Golden_Mile_Complex.jpg",
    "ENTRANCE": "https://upload.wikimedia.org/wikipedia/commons/b/ba/Golden_Mile_Complex%2C_Aug_07.JPG",
    "ATRIUM": "https://upload.wikimedia.org/wikipedia/commons/d/db/Golden_Mile_Complex_7%2C_Aug_07.jpg",
    "THAI": "https://upload.wikimedia.org/wikipedia/commons/c/c5/GoldenMileShops.JPG",
    "GREY": "https://upload.wikimedia.org/wikipedia/commons/7/77/Golden_Mile_Complex%2C_Dec_05.JPG",
    "RESTORE": "https://upload.wikimedia.org/wikipedia/commons/thumb/d/d9/National_Day_Parade_2026_view_from_Kallang_Riverside_-_20270809_-_RSKY_04.jpg/1920px-National_Day_Parade_2026_view_from_Kallang_Riverside_-_20270809_-_RSKY_04.jpg",
    "FACADE2": "https://upload.wikimedia.org/wikipedia/commons/d/dd/Golden_Mile_Complex_4%2C_Aug_07.jpg",
    "ENTRANCE_P": "https://upload.wikimedia.org/wikipedia/commons/d/df/Golden_Mile_Complex_2%2C_Aug_07.JPG",
    "PODIUM": "https://upload.wikimedia.org/wikipedia/commons/4/43/Golden_Mile_Complex_3%2C_Aug_07.JPG",
    "FACADE_P": "https://upload.wikimedia.org/wikipedia/commons/3/35/Golden_Mile_Complex_6%2C_Aug_07.JPG",
    "TOWER": "https://upload.wikimedia.org/wikipedia/commons/b/b3/Golden_Mile_Tower%2C_Dec_05.JPG",
    "PEOPLES": "https://upload.wikimedia.org/wikipedia/commons/5/5e/People%27s_Park_Complex_3.JPG",
}

SLIDES = [
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "PROFILE", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.85, 0.5), (0.85, 0.5), (0.85, 0.5)]},
    {"img": "ATRIUM", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "ENTRANCE_P", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "ENTRANCE", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.15, 0.5), (0.15, 0.5), (0.15, 0.5)]},
    {"img": "THAI", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.4, 0.5), (0.4, 0.5), (0.4, 0.5)]},
    {"img": "PEOPLES", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "FACADE_P", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "GREY", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "RESTORE", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.55, 0.5), (0.55, 0.5), (0.55, 0.5)]},
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "PROFILE", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.85, 0.5), (0.85, 0.5), (0.85, 0.5)]},
]

SCHEDULE = [
    (0.0, 0),
    (5.4, 1),
    (15.925, 2),
    (28.425, 3),
    (46.925, 4),
    (59.3, 5),
    (77.65, 6),
    (92.42500000000001, 7),
    (104.45000000000002, 8),
    (129.525, 9),
    (146.9, 10),
    (161.95000000000002, 11),
]
TOTAL_DURATION = 164.425
TIMING_JSON = "audio/golden-mile-complex-the-vertical-city-that-became-little-thailand-short.timing.json"

BURN_CAPTIONS = True
CAPTION_FONT_RATIO = 0.032
CAPTION_MAX_WIDTH_FRAC = 0.86
CAPTION_Y_FRAC = 0.70

THUMBNAIL = [
    {"img": "HERO", "type": "cover", "pan": (0.5, 0.5)},
    {"img": "ENTRANCE", "type": "cover", "pan": (0.5, 0.5)},
    {"img": "ATRIUM", "type": "cover", "pan": (0.5, 0.5)},
    {"img": "THAI", "type": "cover", "pan": (0.5, 0.5)},
]
