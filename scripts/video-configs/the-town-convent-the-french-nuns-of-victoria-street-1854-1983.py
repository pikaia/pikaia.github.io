# Video config: The Town Convent (main video).
# Twenty-image pool (post + gallery), URL set asserted equal to the finished post + gallery at generation.
# Every photo slide carries a title naming the location or object in the photograph (Chris, 2026-12-09).
# Newspaper slides zoom to the article (Chris, 2026-12-30); portraits letterbox.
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
    {"img": "NIGHT", "type": "cover", "title": "CHIJMES cloister at night", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]},
    {"img": "BEUREL", "type": "letterbox", "title": "Father Jean-Marie Beurel", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.3], [0.5, 0.3], [0.5, 0.3]]},
    {"img": "MATHILDE", "type": "letterbox", "title": "Mother Mathilde Raclot", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.25], [0.5, 0.25], [0.5, 0.25]]},
    {"img": "MAP", "type": "letterbox", "title": "The schools of Mission Ground", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]},
    {"img": "ASSEMBLY", "type": "letterbox", "title": "Assembly time at the Town Convent", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]},
    {"img": "MATHILDE", "type": "letterbox", "title": "Mother Mathilde Raclot, first superior", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.25], [0.5, 0.25], [0.5, 0.25]]},
    {"img": "BABY", "type": "letterbox", "title": "A sister taking a baby in at the convent door", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.35], [0.5, 0.35], [0.5, 0.35]]},
    {"img": "GATE", "type": "cover", "title": "The Gate of Hope, CHIJMES", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]},
    {"img": "OUTDOOR", "type": "letterbox", "title": "An outdoor classroom at the Town Convent", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.35], [0.5, 0.35], [0.5, 0.35]]},
    {"img": "NAIN", "type": "letterbox", "title": "Father Charles Benedict Nain", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.25], [0.5, 0.25], [0.5, 0.25]]},
    {"img": "ST1904", "type": "cover", "title": "New Convent Chapel, The Straits Times, 1904", "zoom": [1.12, 1.06, 1.0], "pan": [[0.26, 0.57], [0.26, 0.57], [0.26, 0.57]]},
    {"img": "FRONT", "type": "cover", "title": "The chapel front on Victoria Street", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.4], [0.5, 0.4], [0.5, 0.4]]},
    {"img": "GLASS", "type": "cover", "title": "Stained glass in the convent chapel", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.4], [0.5, 0.4], [0.5, 0.4]]},
    {"img": "STAIR", "type": "cover", "title": "Spiral staircase in the convent chapel", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]},
    {"img": "ST1924", "type": "cover", "title": "Convent Education, The Straits Times, 1924", "zoom": [1.12, 1.06, 1.0], "pan": [[0.29, 0.61], [0.29, 0.61], [0.29, 0.61]]},
    {"img": "WIJK", "type": "letterbox", "title": "Hotel Van Wijk, Stamford Road", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]},
    {"img": "ST1931", "type": "cover", "title": "Van Wijk Hotel sale, The Straits Times, 1931", "zoom": [1.12, 1.06, 1.0], "pan": [[0.58, 0.14], [0.58, 0.14], [0.58, 0.14]]},
    {"img": "ASSEMBLY", "type": "letterbox", "title": "Town Convent schoolgirls at assembly", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]},
    {"img": "BABY", "type": "letterbox", "title": "The orphanage door at the Town Convent", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.35], [0.5, 0.35], [0.5, 0.35]]},
    {"img": "SFP1951", "type": "cover", "title": "New classrooms, Singapore Free Press, 1951", "zoom": [1.0, 1.06, 1.12], "pan": [[0.73, 0.49], [0.73, 0.49], [0.73, 0.49]]},
    {"img": "HERO", "type": "cover", "title": "The convent on Victoria Street", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]},
    {"img": "CLOISTER", "type": "cover", "title": "The chapel from the cloister", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]},
    {"img": "FRONT", "type": "cover", "title": "CHIJMES Hall, Victoria Street", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.4], [0.5, 0.4], [0.5, 0.4]]},
    {"img": "INTERIOR", "type": "cover", "title": "Inside the former convent chapel", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]},
    {"img": "NIGHT", "type": "cover", "title": "CHIJMES at night", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]},
    {"img": "GATE", "type": "cover", "title": "The Gate of Hope at CHIJMES", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]},
]

SCHEDULE = [
    (0.0, 0),
    (22.125, 1),
    (35.0, 2),
    (56.15, 3),
    (74.9, 4),
    (105.1, 5),
    (119.675, 6),
    (156.825, 7),
    (178.125, 8),
    (193.2, 9),
    (230.0, 10),
    (256.875, 11),
    (271.175, 12),
    (289.325, 13),
    (300.6, 14),
    (312.825, 15),
    (329.5, 16),
    (347.3, 17),
    (357.55, 18),
    (387.85, 19),
    (405.075, 20),
    (416.575, 21),
    (440.875, 22),
    (458.525, 23),
    (483.8, 24),
    (506.6, 25),
    (527.8, 26),
]
TOTAL_DURATION = 538.05
TIMING_JSON = "audio/the-town-convent-the-french-nuns-of-victoria-street-1854-1983.timing.json"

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
    {"img": "MATHILDE", "type": "cover", "pan": (0.5, 0.2)},
    {"img": "ASSEMBLY", "type": "cover", "pan": (0.5, 0.6)},
    {"img": "NIGHT", "type": "cover", "pan": (0.5, 0.5)},
]
