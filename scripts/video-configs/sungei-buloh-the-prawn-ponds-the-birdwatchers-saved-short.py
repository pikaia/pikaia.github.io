# Video config: Sungei Buloh - The Prawn Ponds the Birdwatchers Saved (Short, synopsis re-cut).
# Sentences picked from the full narration: 0,2,3,15,18,20,22,29,33,40,46,55,58
# KELONG is in IMAGES for the thumbnail grid only (step 8.3 checks the grid
# against this config too); no Short slide uses it.
WIDTH, HEIGHT = 1080, 1920

IMAGES = {
    "HERO": "https://upload.wikimedia.org/wikipedia/commons/1/1b/Sungei_Buloh_Wetland_Reserve_202408.jpg",
    "PONDS": "https://upload.wikimedia.org/wikipedia/commons/6/60/Sungei_Buloh_Wetland_Reserve%2C_Singapore.JPG",
    "RIVER": "https://upload.wikimedia.org/wikipedia/commons/1/1e/Sungei_Buloh_Wetland_Reserve_202408_4.jpg",
    "EGRET": "https://upload.wikimedia.org/wikipedia/commons/4/4a/Little_Egret6812%29.jpg",
    "WHIMBREL": "https://upload.wikimedia.org/wikipedia/commons/a/a1/Whimbrel_Q0S0980_-_Flickr_-_Lip_Kee.jpg",
    "SIGN": "https://upload.wikimedia.org/wikipedia/commons/3/33/Sungei_Bulah_Wetland_Park_-_panoramio_%281%29.jpg",
    "OTTER": "https://upload.wikimedia.org/wikipedia/commons/2/2b/Smooth-coated_Otter_%28Lutrogale_perspicillata%29.jpg",
    "JCROC": "https://upload.wikimedia.org/wikipedia/commons/9/91/Juvenile_Crocodile%2C_Sungei_Buloh_Wetland_Reserve%2C_Singapore._%2846240916491%29.jpg",
    "OPENBILL": "https://upload.wikimedia.org/wikipedia/commons/c/cd/Asian_Openbills_at_Sungei_Buloh_Wetland_Reserve%2C_Singapore.jpg",
    "SUNSET": "https://upload.wikimedia.org/wikipedia/commons/e/e6/Canvas_of_colors%2C_Sungei_Buloh_Wetland_Reserve_sunset%2C_Singapore.jpg",
    "KELONG": "https://upload.wikimedia.org/wikipedia/commons/f/fb/Kelong%2C_Sungei_Buloh_Wetlands_Reserve%2C_Singapore_%281668856843%29.jpg",
}

SLIDES = [
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "PONDS", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "RIVER", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "EGRET", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "WHIMBREL", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.45), (0.5, 0.45), (0.5, 0.45)]},
    {"img": "PONDS", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "SIGN", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "SIGN", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "OTTER", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "JCROC", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "HERO", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "OPENBILL", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "SUNSET", "type": "cover", "zoom": [1, 1.05, 1.1], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
]

SCHEDULE = [
    (0.0, 0), (4.025, 1), (20.4, 2), (32.2, 3), (47.875, 4),
    (63.0, 5), (88.0, 6), (98.975, 7), (110.825, 8), (122.6, 9),
    (132.025, 10), (146.475, 11), (163.5, 12),
]
TOTAL_DURATION = 169.275
TIMING_JSON = "audio/sungei-buloh-the-prawn-ponds-the-birdwatchers-saved-short.timing.json"

BURN_CAPTIONS = True
CAPTION_FONT_RATIO = 0.032
CAPTION_MAX_WIDTH_FRAC = 0.86
CAPTION_Y_FRAC = 0.70

THUMBNAIL = [
    {"img": "KELONG", "type": "cover", "pan": (0.5, 0.5)},
    {"img": "PONDS", "type": "cover", "pan": (0.5, 0.5)},
    {"img": "OTTER", "type": "cover", "pan": (0.5, 0.5)},
    {"img": "HERO", "type": "cover", "pan": (0.5, 0.5)},
]
