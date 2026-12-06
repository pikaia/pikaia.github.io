# Video config: Labrador Battery - The Guns Above the Western Approach (Short, synopsis re-cut).
# Sentences picked from the full narration: 0, 1, 3, 5, 8, 18, 29, 34, 35, 37, 40, 48, 52, 57
WIDTH, HEIGHT = 1080, 1920

IMAGES = {
    "DRAGON": "https://upload.wikimedia.org/wikipedia/commons/b/b8/LongYaMen-20060813.jpg",
    "HERO": "https://thumb.wikimedia.org/wikipedia/commons/thumb/6/6b/Fort_Pasir_Panjang%2C_Singapore.jpg/1920px-Fort_Pasir_Panjang%2C_Singapore.jpg",
    "TUN1": "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/12/Labrador_tunnel_1_entrance_20060419.jpg/1920px-Labrador_tunnel_1_entrance_20060419.jpg",
    "PROFILE": "https://upload.wikimedia.org/wikipedia/commons/6/63/Labrador_gun_emplacement_4_gun_profile_20060419.jpg",
    "OLDFORT": "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/11/Labrador_Park_Old_Fort.jpg/1920px-Labrador_Park_Old_Fort.jpg",
    "CLIFF": "https://upload.wikimedia.org/wikipedia/commons/c/c4/Labrador_Park_cliff_overlooking_sea_20060419.jpg",
    "CHANNEL": "https://thumb.wikimedia.org/wikipedia/commons/thumb/9/9c/Labrador_Nature_Reserve_12-11-2023%2840%29.jpg/1920px-Labrador_Nature_Reserve_12-11-2023%2840%29.jpg",
    "GUNREAR": "https://upload.wikimedia.org/wikipedia/commons/7/77/Labrador_gun_emplacement_4_gun_rear_20060419.jpg",
    "OBS": "https://thumb.wikimedia.org/wikipedia/commons/thumb/d/d3/Labrador_observation_post_20060419.jpg/1920px-Labrador_observation_post_20060419.jpg",
    "TUN2": "https://thumb.wikimedia.org/wikipedia/commons/thumb/7/7d/Labrador_tunnel_2_entrance_20060419.jpg/1920px-Labrador_tunnel_2_entrance_20060419.jpg",
    "STORE": "https://upload.wikimedia.org/wikipedia/commons/d/da/Labrador_1892_storeroom_20060419.jpg",
    "ENTRANCE": "https://upload.wikimedia.org/wikipedia/commons/e/e9/Labrador_old_fort_entrance_20060419.jpg",
    "PORT": "https://upload.wikimedia.org/wikipedia/commons/a/ad/Pasir_Panjang_port_from_Labrador_1_20060419.jpg",
}

SLIDES = [
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "CLIFF", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "DRAGON", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "PROFILE", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "OBS", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "PROFILE", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "GUNREAR", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "GUNREAR", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "CHANNEL", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "CHANNEL", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
]

SCHEDULE = [
    (0.0, 0),
    (3.875, 1),
    (13.125, 2),
    (18.075, 3),
    (31.4, 4),
    (43.125, 5),
    (49.675, 6),
    (60.2, 7),
    (78.2, 8),
    (97.525, 9),
    (109.625, 10),
    (123.95, 11),
    (145.1, 12),
    (153.475, 13),
]
TOTAL_DURATION = 173.0
TIMING_JSON = "audio/labrador-battery-the-guns-above-the-western-approach-short.timing.json"

BURN_CAPTIONS = True
CAPTION_FONT_RATIO = 0.032
CAPTION_MAX_WIDTH_FRAC = 0.86
CAPTION_Y_FRAC = 0.70

THUMBNAIL = [
    {"img": "HERO", "type": "cover", "pan": (0.5, 0.5)},
    {"img": "PROFILE", "type": "cover", "pan": (0.5, 0.5)},
    {"img": "TUN1", "type": "cover", "pan": (0.5, 0.5)},
    {"img": "CLIFF", "type": "cover", "pan": (0.5, 0.5)},
]
