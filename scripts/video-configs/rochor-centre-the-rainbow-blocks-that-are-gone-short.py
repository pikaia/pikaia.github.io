# Video config: Rochor Centre - The Rainbow Blocks That Are Gone (Short, synopsis re-cut).
# Sentences picked from the full narration: 0,2,9,15,24,26,30,33,40,43,50,54
# Vertical crops simulated with cover_crop before authoring: COLOURS2006's
# centre slice lands on trees, so its pan moves to (0.3, 0.5) to hold the
# yellow block; NSCBUGIS drops to (0.5, 0.75) to keep the hoarded site in
# frame. PORTRAIT2006's corner figure crops out entirely at centre pan.
# DIAGRAM and SIGNBOARD are in IMAGES for the thumbnail grid / set
# completeness; neither is a Short slide.
WIDTH, HEIGHT = 1080, 1920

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
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "CANAL2014", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "VOIDDECK", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "PORTRAIT2006", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "COLOURS2006", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.3, 0.5), (0.3, 0.5), (0.3, 0.5)]},
    {"img": "PODIUM", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "NSCBUGIS", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.75), (0.5, 0.75), (0.5, 0.75)]},
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "DUSK", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "DEMOLITION", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "NSCTODAY", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
]

SCHEDULE = [
    (0.0, 0), (3.6, 1), (17.725, 2), (30.8, 3), (53.05, 4),
    (61.125, 5), (74.675, 6), (95.025, 7), (113.0, 8), (129.325, 9),
    (140.6, 10), (159.2, 11),
]
TOTAL_DURATION = 163.85
TIMING_JSON = "audio/rochor-centre-the-rainbow-blocks-that-are-gone-short.timing.json"

BURN_CAPTIONS = True
CAPTION_FONT_RATIO = 0.032
CAPTION_MAX_WIDTH_FRAC = 0.86
CAPTION_Y_FRAC = 0.70

THUMBNAIL = [
    {"img": "HERO", "type": "cover", "pan": (0.5, 0.5)},
    {"img": "COLOURS2006", "type": "cover", "pan": (0.3, 0.5)},
    {"img": "DEMOLITION", "type": "cover", "pan": (0.5, 0.5)},
    {"img": "DIAGRAM", "type": "letterbox", "pan": (0.5, 0.5)},
]
