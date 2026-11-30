"""Video config for the Capitol Theatre post.

The pool is the post and gallery's twenty pictures:
the theatre today (2025), the Capitol Building corner
in its dormant, floodlit and hotel lives, the 1973-74
North Bridge Road view (the only working-era frame),
the dormant theatre and its weathered blade sign
(2006), the restored theatre, plaza, foyer and side
entrance (2015), the neon sign (2019 and 2015), the
poster cases (2017), the five-foot way (2023) and the
plaza at Christmas (2016 and 2008).

Named-place audit: every photograph is the Capitol
complex itself, so no sentence sits under a different
place's picture. Era fit: the 1973-74 road view - the
pool's only Shaw-era frame - runs under s57-58, the
Shaw purchase sentences. The dormant photographs
carry the decline, the last film and the sleeping
years (s66-80); the weathered sign carries the last
film (s71-73) and the photographers' sentence (s76)
that describes it. The foyer - the nearest thing to
an interior in the pool - runs under the lobby and
company sentences (s14-15, s24, s47, s85). No
photograph of the opening era or the auditorium
exists in the cleared pool; those beats run on the
restored and night views.

55 slides, 921.28s. Longest dwell 26.45s
(slide 54, the closing sentences); no slide
reaches 30s. Narration: Kokoro with the OpenVoice
clone. Pronunciation: 14 overrides filed 2026-11-29,
NOT ear-verified yet; RKO and MGM added to the
letter-spelled allowlist. AVATAR: first and last
30s, cartoon with motion.
"""


IMAGES = {
    "HERO": "https://upload.wikimedia.org/wikipedia/commons/2/2d/Capitol_Theatre_Singapore_%282025%29_-_IMG_01.jpg",
    "CORNER06": "https://upload.wikimedia.org/wikipedia/commons/8/8e/Capitol_Building%2C_Jan_06.JPG",
    "BLDG06": "https://upload.wikimedia.org/wikipedia/commons/6/69/Capitol_Building.JPG",
    "CORNERNIGHT15": "https://upload.wikimedia.org/wikipedia/commons/5/54/Capitol_Building%2C_Capitol_Piazza%2C_Singapore_-_20150921-01.jpg",
    "FIVEFOOT": "https://upload.wikimedia.org/wikipedia/commons/d/df/Capitol_Building%2C_Singapore_%28130948%29.jpg",
    "XMAS08": "https://upload.wikimedia.org/wikipedia/commons/0/04/Capitol_Building_%283156833336%29.jpg",
    "XMAS16": "https://upload.wikimedia.org/wikipedia/commons/1/1f/Singapore_Capital_Theatre-1_%2831989597732%29.jpg",
    "ROAD7374": "https://upload.wikimedia.org/wikipedia/commons/2/26/Singapore-Capitol_Theatre-1973-74-WUS08204.jpg",
    "DORMANT06": "https://upload.wikimedia.org/wikipedia/commons/5/5b/Old_Capitol.JPG",
    "SIGN06": "https://upload.wikimedia.org/wikipedia/commons/b/bb/CapitolTheatre-Singapore-20061108.jpg",
    "RESTORED15": "https://upload.wikimedia.org/wikipedia/commons/7/78/Capitol_Theatre%2C_Capitol_Piazza%2C_Singapore_-_20150610-02.jpg",
    "PEOPLE15": "https://upload.wikimedia.org/wikipedia/commons/e/e2/Capitol_Theatre%2C_Capitol_Piazza%2C_Singapore_-_20150917-01.jpg",
    "PLAZA": "https://upload.wikimedia.org/wikipedia/commons/5/5c/The_Plaza_and_Capitol_Theatre%2C_Capitol_Piazza%2C_Singapore_-_20150917.jpg",
    "FOYER": "https://upload.wikimedia.org/wikipedia/commons/a/a7/Entrance_of_Capitol_Theatre%2C_Galleria%2C_Capitol_Piazza%2C_Singapore_-_20150610.jpg",
    "SIDEENT": "https://upload.wikimedia.org/wikipedia/commons/0/03/Entrance_of_Capitol_Theatre%2C_Galleria%2C_Capitol_Piazza%2C_Singapore_-_20150917.jpg",
    "SIGN19": "https://upload.wikimedia.org/wikipedia/commons/9/99/Singapore_%28SG%29%2C_Capitol_Theatre_--_2019_--_193711.jpg",
    "NIGHT15": "https://upload.wikimedia.org/wikipedia/commons/7/79/Capitol_Theatre%2C_Capitol_Piazza%2C_Singapore%2C_at_night_-_20150921-01.jpg",
    "NIGHT23": "https://upload.wikimedia.org/wikipedia/commons/c/ca/Capitol_Theatre_at_City_Hall_in_Singapore_-_Ypphotography.jpg",
    "POSTERS17": "https://upload.wikimedia.org/wikipedia/commons/b/b5/Capitol_Piazza%2C_Singapore_%28Unsplash%29.jpg",
    "KEMP19": "https://upload.wikimedia.org/wikipedia/commons/e/e4/Singapore_%28SG%29%2C_Capitol_Theatre_--_2019_--_194029.jpg",
}

# Every image is captioned in the post or its gallery.
CREDITS = {}

# The channel's 2x2 thumbnail grid, in story order: the
# theatre today, the working years, the dormant sign, tonight.
THUMBNAIL = [
    {"img": "HERO", "pan": (0.5, 0.5)},
    {"img": "ROAD7374", "pan": (0.5, 0.5)},
    {"img": "SIGN06", "pan": (0.5, 0.5)},
    {"img": "NIGHT15", "pan": (0.5, 0.5)},
]

_E = "ease-in-out"

SLIDES = [
    {"img": "HERO", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Capitol Theatre today, 2025"},  # 0  (s0-1) (10.93s)
    {"img": "CORNER06", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Capitol Building, the famous corner, 2006"},  # 1  (s2-3) (16.45s)
    {"img": "KEMP19", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The corner at night, 2019"},  # 2  (s4) (14.25s)
    {"img": "BLDG06", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Capitol Building from North Bridge Road, 2006"},  # 3  (s5-6) (23.48s)
    {"img": "CORNERNIGHT15", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Capitol Building floodlit, 2015"},  # 4  (s7-8) (10.47s)
    {"img": "FIVEFOOT", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The five-foot way of Capitol Building, 2023"},  # 5  (s9) (9.00s)
    {"img": "XMAS08", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The corner at Christmas, 2008"},  # 6  (s10-11) (16.92s)
    {"img": "RESTORED15", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The restored theatre, 2015"},  # 7  (s12) (9.03s)
    {"img": "SIDEENT", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The restored side entrance, 2015"},  # 8  (s13) (17.70s)
    {"img": "FOYER", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The foyer entrance, 2015"},  # 9  (s14-15) (18.12s)
    {"img": "PLAZA", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The plaza and the theatre, 2015"},  # 10  (s16-17) (15.88s)
    {"img": "NIGHT23", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The theatre at night, 2023"},  # 11  (s18-19) (16.70s)
    {"img": "POSTERS17", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Poster cases glowing, 2017"},  # 12  (s20) (9.95s)
    {"img": "SIGN19", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The neon blade sign, 2019"},  # 13  (s21) (11.72s)
    {"img": "NIGHT15", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The theatre at night, 2015"},  # 14  (s22) (11.50s)
    {"img": "PEOPLE15", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Back in public life, 2015"},  # 15  (s23) (12.10s)
    {"img": "FOYER", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The foyer entrance, 2015"},  # 16  (s24) (16.80s)
    {"img": "RESTORED15", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The restored theatre, 2015"},  # 17  (s25-26) (16.58s)
    {"img": "POSTERS17", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Poster cases glowing, 2017"},  # 18  (s27-28) (16.07s)
    {"img": "NIGHT23", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The theatre at night, 2023"},  # 19  (s29-31) (15.85s)
    {"img": "CORNER06", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Capitol Building, the famous corner, 2006"},  # 20  (s32-34) (23.73s)
    {"img": "DORMANT06", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The dormant theatre, 2006"},  # 21  (s35-36) (18.23s)
    {"img": "XMAS08", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The corner at Christmas, 2008"},  # 22  (s37) (18.62s)
    {"img": "PEOPLE15", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Back in public life, 2015"},  # 23  (s38-39) (15.52s)
    {"img": "HERO", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Capitol Theatre today, 2025"},  # 24  (s40-41) (5.55s)
    {"img": "SIGN19", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The neon blade sign, 2019"},  # 25  (s42-43) (23.12s)
    {"img": "NIGHT15", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The theatre at night, 2015"},  # 26  (s44-46) (21.00s)
    {"img": "FOYER", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The foyer entrance, 2015"},  # 27  (s47) (20.25s)
    {"img": "DORMANT06", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The dormant theatre, 2006"},  # 28  (s48-49) (18.20s)
    {"img": "XMAS08", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The corner at Christmas, 2008"},  # 29  (s50) (12.18s)
    {"img": "CORNER06", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Capitol Building, the famous corner, 2006"},  # 30  (s51-53) (20.90s)
    {"img": "BLDG06", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Capitol Building from North Bridge Road, 2006"},  # 31  (s54-56) (23.45s)
    {"img": "ROAD7374", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "North Bridge Road, 1973-74"},  # 32  (s57-58) (20.57s)
    {"img": "PEOPLE15", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Back in public life, 2015"},  # 33  (s59) (18.93s)
    {"img": "XMAS16", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The plaza at Christmas, 2016"},  # 34  (s60-62) (16.98s)
    {"img": "FIVEFOOT", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The five-foot way of Capitol Building, 2023"},  # 35  (s63-64) (13.57s)
    {"img": "KEMP19", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The corner at night, 2019"},  # 36  (s65) (8.60s)
    {"img": "CORNERNIGHT15", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Capitol Building floodlit, 2015"},  # 37  (s66-68) (13.00s)
    {"img": "DORMANT06", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The dormant theatre, 2006"},  # 38  (s69-70) (24.93s)
    {"img": "SIGN06", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The weathered blade sign, 2006"},  # 39  (s71-73) (13.38s)
    {"img": "DORMANT06", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The dormant theatre, 2006"},  # 40  (s74-75) (19.00s)
    {"img": "SIGN06", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The weathered blade sign, 2006"},  # 41  (s76) (12.43s)
    {"img": "XMAS08", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The corner at Christmas, 2008"},  # 42  (s77-78) (16.88s)
    {"img": "CORNER06", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Capitol Building, the famous corner, 2006"},  # 43  (s79-80) (23.30s)
    {"img": "RESTORED15", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The restored theatre, 2015"},  # 44  (s81-82) (21.25s)
    {"img": "SIDEENT", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The restored side entrance, 2015"},  # 45  (s83-84) (16.88s)
    {"img": "FOYER", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The foyer entrance, 2015"},  # 46  (s85) (17.23s)
    {"img": "PLAZA", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The plaza and the theatre, 2015"},  # 47  (s86-87) (21.73s)
    {"img": "RESTORED15", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The restored theatre, 2015"},  # 48  (s88-89) (14.93s)
    {"img": "PEOPLE15", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Back in public life, 2015"},  # 49  (s90) (22.55s)
    {"img": "NIGHT15", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The theatre at night, 2015"},  # 50  (s91) (14.60s)
    {"img": "KEMP19", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The corner at night, 2019"},  # 51  (s92-93) (25.65s)
    {"img": "POSTERS17", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Poster cases glowing, 2017"},  # 52  (s94) (3.75s)
    {"img": "NIGHT23", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The theatre at night, 2023"},  # 53  (s95) (24.48s)
    {"img": "HERO", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Capitol Theatre today, 2025"},  # 54  (s96-97) (26.45s)
]

SCHEDULE = [
    (0.000, 0), (10.925, 1), (27.375, 2),
    (41.625, 3), (65.100, 4), (75.575, 5),
    (84.575, 6), (101.500, 7), (110.525, 8),
    (128.225, 9), (146.350, 10), (162.225, 11),
    (178.925, 12), (188.875, 13), (200.600, 14),
    (212.100, 15), (224.200, 16), (241.000, 17),
    (257.575, 18), (273.650, 19), (289.500, 20),
    (313.225, 21), (331.450, 22), (350.075, 23),
    (365.600, 24), (371.150, 25), (394.275, 26),
    (415.275, 27), (435.525, 28), (453.725, 29),
    (465.900, 30), (486.800, 31), (510.250, 32),
    (530.825, 33), (549.750, 34), (566.725, 35),
    (580.300, 36), (588.900, 37), (601.900, 38),
    (626.825, 39), (640.200, 40), (659.200, 41),
    (671.625, 42), (688.500, 43), (711.800, 44),
    (733.050, 45), (749.925, 46), (767.150, 47),
    (788.875, 48), (803.800, 49), (826.350, 50),
    (840.950, 51), (866.600, 52), (870.350, 53),
    (894.825, 54),
]
TOTAL_DURATION = 921.275
TIMING_JSON = "audio/capitol-theatre-the-picture-palace-that-came-back.timing.json"

AVATAR = {"ranges": [(0, 30), (-30, None)], "motion": True}
