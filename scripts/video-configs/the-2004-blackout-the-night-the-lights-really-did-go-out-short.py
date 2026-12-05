# Video config: The 2004 Blackout - The Night the Lights Really Did Go Out (Short, synopsis re-cut).
# Sentences picked from the full narration: 0,2,3,8,18,22,23,32,33,38,41,45,48
# Vertical crops simulated with cover_crop before authoring: STRAITS moves
# to pan_x 0.18 to hold Senoko's chimneys across the water, and SENOKO to
# pan_x 0.15 - its centre slice falls between the chimney pairs and shows
# only rooftops. SERAYA (632x379) is in IMAGES for set completeness but is
# not a Short slide or thumbnail cell: a vertical slice of it would upscale
# about five times.
WIDTH, HEIGHT = 1080, 1920

IMAGES = {
    "HERO": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e5/Singapore_%28SG%29%2C_Marina_Bay%2C_Night_View_--_2019_--_4682.jpg/1920px-Singapore_%28SG%29%2C_Marina_Bay%2C_Night_View_--_2019_--_4682.jpg",
    "DIAGRAM": "/assets/images/2004-blackout/blackout-chain-diagram.jpg",
    "JURONG": "https://upload.wikimedia.org/wikipedia/commons/8/89/Jurong_Island_June_2026.jpg",
    "TUAS": "https://upload.wikimedia.org/wikipedia/commons/e/e6/Kraftwerk_Tuas.jpg",
    "SERAYA": "https://upload.wikimedia.org/wikipedia/commons/d/db/Power_Seraya_Power_Station.jpg",
    "SENOKO": "https://upload.wikimedia.org/wikipedia/commons/d/d2/Senoko_Power_Station.JPG",
    "CBD": "https://upload.wikimedia.org/wikipedia/commons/thumb/2/27/Skylines_of_the_Central_Business_District%2C_Singapore_at_dusk.jpg/1920px-Skylines_of_the_Central_Business_District%2C_Singapore_at_dusk.jpg",
    "PANO": "https://upload.wikimedia.org/wikipedia/commons/b/b9/Panorama_view_of_Singapore_Senoko_power_station_from_in_front_of_Zon_Hotel_in_Malaysia_-_panoramio.jpg",
    "STRAITS": "https://upload.wikimedia.org/wikipedia/commons/6/68/Johor_Straits_3.jpg",
    "JURONG2011": "/assets/images/2004-blackout/jurong-island-2011.jpg",
}

SLIDES = [
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "JURONG", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "HERO", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "JURONG2011", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "TUAS", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "TUAS", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "CBD", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "CBD", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "JURONG2011", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "STRAITS", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.18, 0.5), (0.18, 0.5), (0.18, 0.5)]},
    {"img": "SENOKO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.15, 0.5), (0.15, 0.5), (0.15, 0.5)]},
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
]

SCHEDULE = [
    (0.0, 0), (5.05, 1), (21.7, 2), (31.975, 3), (51.55, 4),
    (66.275, 5), (73.1, 6), (83.175, 7), (100.975, 8), (111.875, 9),
    (121.475, 10), (139.475, 11), (161.85, 12),
]
TOTAL_DURATION = 166.775
TIMING_JSON = "audio/the-2004-blackout-the-night-the-lights-really-did-go-out-short.timing.json"

BURN_CAPTIONS = True
CAPTION_FONT_RATIO = 0.032
CAPTION_MAX_WIDTH_FRAC = 0.86
CAPTION_Y_FRAC = 0.70

THUMBNAIL = [
    {"img": "HERO", "type": "cover", "pan": (0.5, 0.5)},
    {"img": "JURONG", "type": "cover", "pan": (0.5, 0.5)},
    {"img": "DIAGRAM", "type": "letterbox", "pan": (0.5, 0.5)},
    {"img": "CBD", "type": "cover", "pan": (0.5, 0.5)},
]
