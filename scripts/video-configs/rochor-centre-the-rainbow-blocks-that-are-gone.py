# Video config: Rochor Centre - The Rainbow Blocks That Are Gone (main video).
# Twelve-image pool (post + gallery). PORTRAIT2006 and DUSK are strong
# portraits (aspect < 1.0) and letterbox in the landscape frame; the DIAGRAM
# letterboxes by the graphic rule; everything else covers. The SIGNBOARD
# slide at sentence 42 is the carpark closure notice itself.
IMAGES = {
    "HERO": "https://upload.wikimedia.org/wikipedia/commons/2/2c/Rochor_Centre%2C_Singapore_-_20160402.jpg",
    "DIAGRAM": "/assets/images/rochor-centre/rochor-centre-diagram.jpg",
    "PODIUM": "https://upload.wikimedia.org/wikipedia/commons/d/dd/Podium_and_Tower_Style.jpg",
    "VOIDDECK": "https://upload.wikimedia.org/wikipedia/commons/0/09/Void_Deck_on_Rochor_Area.jpg",
    "COLOURS2006": "https://upload.wikimedia.org/wikipedia/commons/2/2e/Rochor_Centre%2C_Jan_06.JPG",
    "SIGNBOARD": "https://upload.wikimedia.org/wikipedia/commons/6/6a/Carpark_closure_signboard.jpg",
    "DEMOLITION": "https://upload.wikimedia.org/wikipedia/commons/e/e4/Dismantling_of_Rochor_Centre_Shot_on_October_2018.jpg",
    "NSCTODAY": "/assets/images/rochor-centre/nsc-rochor-2024.jpg",
    "CANAL2014": "https://upload.wikimedia.org/wikipedia/commons/0/06/Rochor_Centre%2C_Singapore_-_20140122.jpg",
    "PORTRAIT2006": "https://upload.wikimedia.org/wikipedia/commons/7/7e/Rochor_Centre.JPG",
    "DUSK": "https://upload.wikimedia.org/wikipedia/commons/8/88/Chuttersnap_2016-11-10_%28Unsplash%29.jpg",
    "NSCBUGIS": "https://upload.wikimedia.org/wikipedia/commons/2/21/NSC_Construction_site_at_Bugis.jpg",
}

SLIDES = [
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
    {"img": "NSCTODAY", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.53, 0.5), (0.5, 0.5), (0.47, 0.5)]},
    {"img": "CANAL2014", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
    {"img": "COLOURS2006", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.53, 0.5), (0.5, 0.5), (0.47, 0.5)]},
    {"img": "DEMOLITION", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
    {"img": "DUSK", "type": "letterbox", "zoom": [1, 1.04, 1.08], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "DIAGRAM", "type": "letterbox", "zoom": [1, 1.04, 1.08], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "PODIUM", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
    {"img": "VOIDDECK", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.53, 0.5), (0.5, 0.5), (0.47, 0.5)]},
    {"img": "PODIUM", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
    {"img": "PORTRAIT2006", "type": "letterbox", "zoom": [1, 1.04, 1.08], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "CANAL2014", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.53, 0.5), (0.5, 0.5), (0.47, 0.5)]},
    {"img": "DUSK", "type": "letterbox", "zoom": [1, 1.04, 1.08], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
    {"img": "COLOURS2006", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.53, 0.5), (0.5, 0.5), (0.47, 0.5)]},
    {"img": "CANAL2014", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
    {"img": "COLOURS2006", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
    {"img": "HERO", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.53, 0.5), (0.5, 0.5), (0.47, 0.5)]},
    {"img": "PODIUM", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
    {"img": "VOIDDECK", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.53, 0.5), (0.5, 0.5), (0.47, 0.5)]},
    {"img": "DIAGRAM", "type": "letterbox", "zoom": [1, 1.04, 1.08], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "NSCBUGIS", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
    {"img": "PODIUM", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.53, 0.5), (0.5, 0.5), (0.47, 0.5)]},
    {"img": "PORTRAIT2006", "type": "letterbox", "zoom": [1, 1.04, 1.08], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "DUSK", "type": "letterbox", "zoom": [1, 1.04, 1.08], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "SIGNBOARD", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
    {"img": "CANAL2014", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.53, 0.5), (0.5, 0.5), (0.47, 0.5)]},
    {"img": "SIGNBOARD", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.53, 0.5), (0.5, 0.5), (0.47, 0.5)]},
    {"img": "DEMOLITION", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
    {"img": "NSCTODAY", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.53, 0.5), (0.5, 0.5), (0.47, 0.5)]},
    {"img": "NSCBUGIS", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
    {"img": "NSCTODAY", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
    {"img": "HERO", "type": "cover", "zoom": [1.1, 1.05, 1], "pan": [(0.53, 0.5), (0.5, 0.5), (0.47, 0.5)]},
    {"img": "CANAL2014", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.47, 0.5), (0.5, 0.5), (0.53, 0.5)]},
]

SCHEDULE = [
    (0.0, 0), (3.6, 1), (17.85, 2), (31.975, 3), (45.95, 4),
    (60.025, 5), (83.85, 6), (109.8, 7), (122.875, 8), (142.2, 9),
    (162.55, 10), (173.375, 11), (195.625, 12), (211.25, 13), (233.075, 14),
    (241.35, 15), (267.0, 16), (291.525, 17), (313.775, 18), (336.8, 19),
    (358.825, 20), (379.175, 21), (399.5, 22), (417.475, 23), (428.7, 24),
    (441.525, 25), (460.375, 26), (482.1, 27), (496.85, 28), (514.075, 29),
    (533.85, 30), (543.275, 31), (557.45, 32), (584.65, 33), (607.15, 34),
]
TOTAL_DURATION = 627.25
TIMING_JSON = "audio/rochor-centre-the-rainbow-blocks-that-are-gone.timing.json"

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
    {"img": "COLOURS2006", "type": "cover", "pan": (0.5, 0.5)},
    {"img": "DEMOLITION", "type": "cover", "pan": (0.5, 0.5)},
    {"img": "DIAGRAM", "type": "letterbox", "pan": (0.5, 0.5)},
]
