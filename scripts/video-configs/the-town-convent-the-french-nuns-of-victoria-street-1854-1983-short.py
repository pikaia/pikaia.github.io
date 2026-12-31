# Video config: The Town Convent (Short, synopsis re-cut).
# Points: 129 years on Victoria Street (s0-1); marry and dine today (s3); sisters land 1854 (s8);
# Town Convent named (s13); Gate of Hope (s18); chapel a gem, 1904 (s28); bombs 1942 (s36);
# last Mass 1983 (s44); reopened as CHIJMES (s48); still standing, serves dinner (s54).
# Sentences picked from the full narration: 0, 1, 3, 8, 13, 18, 28, 36, 44, 48, 54
# Every photo slide carries a title naming the location or object in the photograph (Chris, 2026-12-09).
WIDTH, HEIGHT = 1080, 1920

IMAGES = {
    "HERO": "https://thumb.wikimedia.org/wikipedia/commons/thumb/a/a6/Convent_of_the_Holy_Infant_Jesus_aan_Victoria_Street_te_Singapore%2C_KITLV_104798.tiff/lossy-page1-1920px-Convent_of_the_Holy_Infant_Jesus_aan_Victoria_Street_te_Singapore%2C_KITLV_104798.tiff.jpg",
    "INTERIOR": "https://thumb.wikimedia.org/wikipedia/commons/thumb/9/91/CHIJMES_Chapel%2C_Singapore_%282023%29_-_img_04.jpg/1920px-CHIJMES_Chapel%2C_Singapore_%282023%29_-_img_04.jpg",
    "NIGHT": "https://thumb.wikimedia.org/wikipedia/commons/thumb/8/80/CHIJMES%2C_Singapore%2C_at_night_%282023%29-L1003732.jpg/1920px-CHIJMES%2C_Singapore%2C_at_night_%282023%29-L1003732.jpg",
    "MATHILDE": "/assets/images/chancery/mathilde-raclot.jpg",
    "MAP": "/assets/images/chancery/mission-ground-map.jpg",
    "BABY": "/assets/images/chancery/sister-taking-baby.jpg",
    "NAIN": "/assets/images/chancery/charles-nain.jpg",
    "BEUREL": "/assets/images/chancery/jean-marie-beurel.jpg",
    "FRONT": "https://thumb.wikimedia.org/wikipedia/commons/thumb/f/f0/Singapore_CHIJMES-in-30-Victoria-Street-01.jpg/1920px-Singapore_CHIJMES-in-30-Victoria-Street-01.jpg",
    "STAIR": "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/43/Chijmes_Chapel%2C_Singapore_%281790482591%29.jpg/1920px-Chijmes_Chapel%2C_Singapore_%281790482591%29.jpg",
    "CLOISTER": "https://thumb.wikimedia.org/wikipedia/commons/thumb/e/eb/CHIJMES_Chapel%2C_Singapore_%282023%29_-_img_01.jpg/1920px-CHIJMES_Chapel%2C_Singapore_%282023%29_-_img_01.jpg",
    "ASSEMBLY": "/assets/images/chancery/town-convent-assembly.jpg",
    "OUTDOOR": "/assets/images/chancery/outdoor-classroom.jpg",
    "GATE": "https://upload.wikimedia.org/wikipedia/commons/5/50/CHIJMES_%E2%80%93_The_Gate_of_Hope_%28447598265%29.jpg",
    "GLASS": "https://upload.wikimedia.org/wikipedia/commons/b/b2/CHIJMES_25.JPG",
    "ST1904": "/assets/images/straits-times-1904-06-10-page-5.jpg",
    "ST1924": "/assets/images/straits-times-1924-11-25-page-10.jpg",
    "WIJK": "/assets/images/chancery/hotel-van-wijk.jpg",
    "ST1931": "/assets/images/straits-times-1931-09-09-page-12.jpg",
    "SFP1951": "/assets/images/singapore-free-press-1951-03-08-page-5.jpg"
}

SLIDES = [
    {"img": "HERO", "type": "cover", "title": "Convent of the Holy Infant Jesus, Victoria Street", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]},
    {"img": "ASSEMBLY", "type": "letterbox", "title": "Assembly time at the Town Convent", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]},
    {"img": "NIGHT", "type": "cover", "title": "CHIJMES cloister at night", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]},
    {"img": "MATHILDE", "type": "letterbox", "title": "Mother Mathilde Raclot", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.25], [0.5, 0.25], [0.5, 0.25]]},
    {"img": "MAP", "type": "letterbox", "title": "The schools of Mission Ground", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]},
    {"img": "BABY", "type": "letterbox", "title": "A sister taking a baby in at the convent door", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.35], [0.5, 0.35], [0.5, 0.35]]},
    {"img": "ST1904", "type": "cover", "title": "New Convent Chapel, The Straits Times, 1904", "zoom": [1.0, 1.06, 1.12], "pan": [[0.26, 0.57], [0.26, 0.57], [0.26, 0.57]]},
    {"img": "FRONT", "type": "cover", "title": "The chapel front on Victoria Street", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.4], [0.5, 0.4], [0.5, 0.4]]},
    {"img": "GATE", "type": "cover", "title": "The Gate of Hope, CHIJMES", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]},
    {"img": "INTERIOR", "type": "cover", "title": "Inside the former convent chapel", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]},
    {"img": "NIGHT", "type": "cover", "title": "CHIJMES at night", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]},
]

SCHEDULE = [
    (0.0, 0),
    (7.15, 1),
    (22.125, 2),
    (28.225, 3),
    (37.05, 4),
    (45.875, 5),
    (56.7, 6),
    (71.0, 7),
    (81.25, 8),
    (89.725, 9),
    (103.625, 10),
]
TOTAL_DURATION = 109.95
TIMING_JSON = "audio/the-town-convent-the-french-nuns-of-victoria-street-1854-1983-short.timing.json"

BURN_CAPTIONS = True
CAPTION_FONT_RATIO = 0.032
CAPTION_MAX_WIDTH_FRAC = 0.86
CAPTION_Y_FRAC = 0.70

THUMBNAIL = [
    {"img": "HERO", "type": "cover", "pan": (0.5, 0.5)},
    {"img": "MATHILDE", "type": "cover", "pan": (0.5, 0.2)},
    {"img": "ASSEMBLY", "type": "cover", "pan": (0.5, 0.6)},
    {"img": "NIGHT", "type": "cover", "pan": (0.5, 0.5)},
]
