# Video config: The 2004 Blackout - The Night the Lights Really Did Go Out (main video).
# Ten-image pool (post + gallery). The DIAGRAM letterboxes by the graphic
# rule; everything else covers. SERAYA is the only cleared photo of Power
# Seraya station and is low-resolution (632x379) - it will look soft.
# SENOKO pans up (0.5, 0.3) so the chimney tops stay in the 16:9 window.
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
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
    {"img": "HERO", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.53, 0.5), (0.5, 0.5), (0.47, 0.5)]},
    {"img": "JURONG", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
    {"img": "CBD", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.53, 0.5), (0.5, 0.5), (0.47, 0.5)]},
    {"img": "JURONG2011", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
    {"img": "JURONG", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.53, 0.5), (0.5, 0.5), (0.47, 0.5)]},
    {"img": "TUAS", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
    {"img": "JURONG2011", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.53, 0.5), (0.5, 0.5), (0.47, 0.5)]},
    {"img": "JURONG", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
    {"img": "TUAS", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.53, 0.5), (0.5, 0.5), (0.47, 0.5)]},
    {"img": "DIAGRAM", "type": "letterbox", "zoom": [1, 1.04, 1.08], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "DIAGRAM", "type": "letterbox", "zoom": [1.08, 1.04, 1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "SERAYA", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
    {"img": "TUAS", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.53, 0.5), (0.5, 0.5), (0.47, 0.5)]},
    {"img": "STRAITS", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
    {"img": "PANO", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.53, 0.5), (0.5, 0.5), (0.47, 0.5)]},
    {"img": "CBD", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
    {"img": "DIAGRAM", "type": "letterbox", "zoom": [1, 1.04, 1.08], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "SENOKO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.3), (0.5, 0.3), (0.53, 0.3)]},
    {"img": "JURONG", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.53, 0.5), (0.5, 0.5), (0.47, 0.5)]},
    {"img": "JURONG2011", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
    {"img": "TUAS", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.53, 0.5), (0.5, 0.5), (0.47, 0.5)]},
    {"img": "CBD", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
    {"img": "JURONG", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.53, 0.5), (0.5, 0.5), (0.47, 0.5)]},
    {"img": "SENOKO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.3), (0.5, 0.3), (0.53, 0.3)]},
    {"img": "CBD", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.53, 0.5), (0.5, 0.5), (0.47, 0.5)]},
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
]

SCHEDULE = [
    (0.0, 0), (5.05, 1), (14.025, 2), (30.675, 3), (40.95, 4),
    (55.575, 5), (65.45, 6), (90.225, 7), (111.475, 8), (126.875, 9),
    (141.05, 10), (162.15, 11), (183.825, 12), (205.475, 13), (221.45, 14),
    (238.4, 15), (261.075, 16), (278.275, 17), (303.175, 18), (331.875, 19),
    (341.075, 20), (359.225, 21), (384.95, 22), (406.8, 23), (423.575, 24),
    (450.725, 25), (458.95, 26), (484.85, 27),
]
TOTAL_DURATION = 509.25
TIMING_JSON = "audio/the-2004-blackout-the-night-the-lights-really-did-go-out.timing.json"

AVATAR = {
    "ranges": [(0, 30), (-30, None)],
    "corner": "bottom-right",
    "size": 0.20,
    "margin": 0.03,
    "fade": 0.3,
    "style": "cartoon",
}

THUMBNAIL = [
    {"img": "HERO", "type": "cover", "pan": (0.5, 0.5)},
    {"img": "DIAGRAM", "type": "letterbox", "pan": (0.5, 0.5)},
    {"img": "SERAYA", "type": "cover", "pan": (0.5, 0.5)},
    {"img": "JURONG", "type": "cover", "pan": (0.5, 0.5)},
]
