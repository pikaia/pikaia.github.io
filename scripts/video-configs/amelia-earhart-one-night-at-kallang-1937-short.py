# Video config: Amelia Earhart (Short, synopsis re-cut).
# Sentences picked from the full narration: 0, 1, 2, 9, 17, 24, 26, 27, 35, 47, 48
# Every photo slide carries a title naming what the photograph shows.
WIDTH, HEIGHT = 1080, 1920
IMAGES = {
    "NOSE": "https://upload.wikimedia.org/wikipedia/commons/b/b7/Amelia_Earhart_standing_under_nose_of_her_Lockheed_Model_10-E_Electra.jpg",
    "COCKPIT": "https://upload.wikimedia.org/wikipedia/commons/e/eb/Amelia_earhart_1937.jpg",
    "BEFORE": "https://upload.wikimedia.org/wikipedia/commons/9/9e/Amelia_Earhart_-_GPN-2002-000211_%28restored%29.jpg",
    "WEARNE": "https://upload.wikimedia.org/wikipedia/commons/6/64/Wearne%27s_Air_Service%2C_Rapide.jpg",
    "TERMINAL": "https://upload.wikimedia.org/wikipedia/commons/f/f3/Kallang_Airport_Terminal.jpg",
    "BUFFALO": "https://upload.wikimedia.org/wikipedia/commons/7/72/Kallang_1941.jpg",
    "AERIAL45": "https://upload.wikimedia.org/wikipedia/commons/d/d4/Kallang_Airport_aerial_photo_1945.jpg",
    "BASIN45": "https://upload.wikimedia.org/wikipedia/commons/3/3c/Kallang_Airport_and_Basin_area_1945.jpg",
    "RUNWAY45": "https://upload.wikimedia.org/wikipedia/commons/e/e4/Kallang_Airport_runway_1945.jpg"
}
SLIDES = [
    {
        "img": "NOSE",
        "type": "cover",
        "title": "Amelia Earhart under the Electra's nose, 1937",
        "zoom": [
            1.0,
            1.06,
            1.12
        ],
        "pan": [
            [
                0.5,
                0.5
            ],
            [
                0.5,
                0.5
            ],
            [
                0.5,
                0.5
            ]
        ],
        "ease": "ease-in-out"
    },
    {
        "img": "AERIAL45",
        "type": "cover",
        "title": "Kallang Airport from the air, 1945",
        "zoom": [
            1.12,
            1.06,
            1.0
        ],
        "pan": [
            [
                0.5,
                0.5
            ],
            [
                0.5,
                0.5
            ],
            [
                0.5,
                0.5
            ]
        ],
        "ease": "ease-in-out"
    },
    {
        "img": "BEFORE",
        "type": "cover",
        "title": "Earhart before the Lockheed Electra",
        "zoom": [
            1.0,
            1.06,
            1.12
        ],
        "pan": [
            [
                0.5,
                0.5
            ],
            [
                0.5,
                0.5
            ],
            [
                0.5,
                0.5
            ]
        ],
        "ease": "ease-in-out"
    },
    {
        "img": "WEARNE",
        "type": "cover",
        "title": "Wearne's Rapide at the Kallang terminal, about 1937",
        "zoom": [
            1.12,
            1.06,
            1.0
        ],
        "pan": [
            [
                0.5,
                0.5
            ],
            [
                0.5,
                0.5
            ],
            [
                0.5,
                0.5
            ]
        ],
        "ease": "ease-in-out"
    },
    {
        "img": "COCKPIT",
        "type": "cover",
        "title": "Earhart in the Electra's cockpit, 1937",
        "zoom": [
            1.0,
            1.06,
            1.12
        ],
        "pan": [
            [
                0.5,
                0.5
            ],
            [
                0.5,
                0.5
            ],
            [
                0.5,
                0.5
            ]
        ],
        "ease": "ease-in-out"
    },
    {
        "img": "TERMINAL",
        "type": "cover",
        "title": "The conserved Kallang terminal today",
        "zoom": [
            1.12,
            1.06,
            1.0
        ],
        "pan": [
            [
                0.5,
                0.5
            ],
            [
                0.5,
                0.5
            ],
            [
                0.5,
                0.5
            ]
        ],
        "ease": "ease-in-out"
    },
    {
        "img": "BASIN45",
        "type": "cover",
        "title": "Kallang Airport and Basin, 1945",
        "zoom": [
            1.0,
            1.06,
            1.12
        ],
        "pan": [
            [
                0.5,
                0.5
            ],
            [
                0.5,
                0.5
            ],
            [
                0.5,
                0.5
            ]
        ],
        "ease": "ease-in-out"
    },
    {
        "img": "NOSE",
        "type": "cover",
        "title": "Amelia Earhart and her Electra, 1937",
        "zoom": [
            1.12,
            1.06,
            1.0
        ],
        "pan": [
            [
                0.5,
                0.5
            ],
            [
                0.5,
                0.5
            ],
            [
                0.5,
                0.5
            ]
        ],
        "ease": "ease-in-out"
    }
]
SCHEDULE = [[0.0, 0], [18.325, 1], [23.8, 2], [27.15, 3], [31.675, 4], [45.925, 5], [49.3, 6], [52.2, 7]]
TOTAL_DURATION = 65.85
TIMING_JSON = "audio/amelia-earhart-one-night-at-kallang-1937-short.timing.json"
BURN_CAPTIONS = True
CAPTION_FONT_RATIO = 0.032
CAPTION_MAX_WIDTH_FRAC = 0.86
CAPTION_Y_FRAC = 0.70
THUMBNAIL = [{"img": "NOSE", "type": "cover", "pan": (0.5, 0.4)}, {"img": "WEARNE", "type": "cover", "pan": (0.5, 0.5)}, {"img": "AERIAL45", "type": "cover", "pan": (0.5, 0.5)}, {"img": "TERMINAL", "type": "cover", "pan": (0.5, 0.4)}]
