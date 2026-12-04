# Video config: National Theatre - The People's Theatre Under an Open Roof (Short, synopsis re-cut).
# Sentences picked from the full narration: 0,1,4,9,17,24,31,41,45,48,52,53
# ARMSTRONG's vertical pan keeps his face in the crop window, and SITE2007's
# keeps the tall marker readable (both simulated with cover_crop beforehand).
# DIAGRAM and MRTEXT are in IMAGES for the thumbnail grid / set completeness;
# the diagram is not a Short slide (a landscape graphic slices badly vertical).
WIDTH, HEIGHT = 1080, 1920

IMAGES = {
    "HERO": "https://upload.wikimedia.org/wikipedia/commons/4/49/Singapore-National_Theater-1973-74-WUS08168.jpg",
    "DIAGRAM": "/assets/images/national-theatre/national-theatre-diagram.jpg",
    "ARMSTRONG": "https://upload.wikimedia.org/wikipedia/commons/0/0e/Louis_Armstrong_restored.jpg",
    "SITE2007": "https://upload.wikimedia.org/wikipedia/commons/4/4f/Historical_Site_of_National_Theatre%E2%80%94Singapore.jpg",
    "MRTEXT": "https://upload.wikimedia.org/wikipedia/commons/c/c0/Fortcanningstnexterior.jpg",
    "MRTEXITA": "https://upload.wikimedia.org/wikipedia/commons/1/1c/DT20_Fort_Canning_MRT_Exit_A_20210228_164111.jpg",
}

SLIDES = [
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "SITE2007", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.4, 0.5), (0.4, 0.5), (0.4, 0.5)]},
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "ARMSTRONG", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.85, 0.35), (0.85, 0.35), (0.85, 0.35)]},
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "SITE2007", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.4, 0.5), (0.4, 0.5), (0.4, 0.5)]},
    {"img": "MRTEXITA", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "SITE2007", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.4, 0.5), (0.4, 0.5), (0.4, 0.5)]},
]

SCHEDULE = [
    (0.0, 0), (4.175, 1), (13.65, 2), (30.725, 3), (50.625, 4),
    (76.5, 5), (97.25, 6), (118.6, 7), (128.875, 8), (143.3, 9),
    (158.975, 10), (165.025, 11),
]
TOTAL_DURATION = 171.15
TIMING_JSON = "audio/national-theatre-the-peoples-theatre-under-an-open-roof-short.timing.json"

BURN_CAPTIONS = True
CAPTION_FONT_RATIO = 0.032
CAPTION_MAX_WIDTH_FRAC = 0.86
CAPTION_Y_FRAC = 0.70

THUMBNAIL = [
    {"img": "SITE2007", "type": "cover", "pan": (0.4, 0.5)},
    {"img": "ARMSTRONG", "type": "cover", "pan": (0.85, 0.35)},
    {"img": "MRTEXT", "type": "cover", "pan": (0.5, 0.5)},
    {"img": "HERO", "type": "cover", "pan": (0.5, 0.5)},
]
