"""Short config for the Capitol Theatre post - a synopsis re-cut.

Built with: python scripts/build_short_audio.py capitol-theatre-the-picture-palace-that-came-back 1,3,12,21,23,43,52,59,72,74,78,87,95,97
(14 sentences, 169.68s - under the 3-minute
Shorts ceiling with margin, and well over TikTok's
1-minute floor.)

The post's points, and the sentences that carry each:
1. Everyone photographs the corner - the wrong
   building. (s1)
2. The picture palace hides behind it. (s3)
3. One man behind it: Namazie. (s12)
4. Opening night, 22 May 1930: Rio Rita. (s21)
5. The first cinema built for the talkies. (s23)
6. The family who lived in the lobby. (s43)
7. The night the facade fell, December 1944. (s52)
8. Shaw's flagship: an ice rink on stage, 1951. (s59)
9. The last film: Soldier, 29 December 1998. (s72)
10. Seventeen years asleep. (s74)
11. Saved by conservation, 2007. (s78)
12. Seats that rotate flat in under eight
    minutes. (s87)
13. Films home for good: Classics at Capitol,
    2025. (s95)
14. The closing line. (s97)

Compression casualties, noted honestly: the sound
failure on opening night, the founder's death and
the liquidation, the pageant-and-revue detail, the
zodiac and Pegasus note, the hotel dispute and
buyout, and the Kempinski management handover -
the spine (wrong building, palace, founder, opening,
talkies, the family, the explosion, Shaw, the last
film, the sleep, conservation, the rotating seats,
films back, the closing) is intact.

Every slide is letterboxed and carries its photo
title, as in the main config. All Short titles are
42 characters or under (standing rule, 2026-11-24).
All four THUMBNAIL keys (HERO, ROAD7374, SIGN06,
NIGHT15) are in IMAGES; ROAD7374 is carried for the
thumbnail grid though no Short slide uses it.
"""

WIDTH, HEIGHT = 1080, 1920


IMAGES = {
    "CORNER06": "https://upload.wikimedia.org/wikipedia/commons/8/8e/Capitol_Building%2C_Jan_06.JPG",
    "HERO": "https://upload.wikimedia.org/wikipedia/commons/2/2d/Capitol_Theatre_Singapore_%282025%29_-_IMG_01.jpg",
    "RESTORED15": "https://upload.wikimedia.org/wikipedia/commons/7/78/Capitol_Theatre%2C_Capitol_Piazza%2C_Singapore_-_20150610-02.jpg",
    "SIGN19": "https://upload.wikimedia.org/wikipedia/commons/9/99/Singapore_%28SG%29%2C_Capitol_Theatre_--_2019_--_193711.jpg",
    "PEOPLE15": "https://upload.wikimedia.org/wikipedia/commons/e/e2/Capitol_Theatre%2C_Capitol_Piazza%2C_Singapore_-_20150917-01.jpg",
    "FOYER": "https://upload.wikimedia.org/wikipedia/commons/a/a7/Entrance_of_Capitol_Theatre%2C_Galleria%2C_Capitol_Piazza%2C_Singapore_-_20150610.jpg",
    "DORMANT06": "https://upload.wikimedia.org/wikipedia/commons/5/5b/Old_Capitol.JPG",
    "PLAZA": "https://upload.wikimedia.org/wikipedia/commons/5/5c/The_Plaza_and_Capitol_Theatre%2C_Capitol_Piazza%2C_Singapore_-_20150917.jpg",
    "SIGN06": "https://upload.wikimedia.org/wikipedia/commons/b/bb/CapitolTheatre-Singapore-20061108.jpg",
    "XMAS08": "https://upload.wikimedia.org/wikipedia/commons/0/04/Capitol_Building_%283156833336%29.jpg",
    "BLDG06": "https://upload.wikimedia.org/wikipedia/commons/6/69/Capitol_Building.JPG",
    "SIDEENT": "https://upload.wikimedia.org/wikipedia/commons/0/03/Entrance_of_Capitol_Theatre%2C_Galleria%2C_Capitol_Piazza%2C_Singapore_-_20150917.jpg",
    "NIGHT23": "https://upload.wikimedia.org/wikipedia/commons/c/ca/Capitol_Theatre_at_City_Hall_in_Singapore_-_Ypphotography.jpg",
    "NIGHT15": "https://upload.wikimedia.org/wikipedia/commons/7/79/Capitol_Theatre%2C_Capitol_Piazza%2C_Singapore%2C_at_night_-_20150921-01.jpg",
    "ROAD7374": "https://upload.wikimedia.org/wikipedia/commons/2/26/Singapore-Capitol_Theatre-1973-74-WUS08204.jpg",
}

CREDITS = {}

_E = "ease-in-out"
_LB = {"type": "letterbox", "zoom": [1.0, 1.03, 1.06], "pan": [(0.5, 0.5)] * 3, "ease": _E}

SLIDES = [
    {"img": "CORNER06", **_LB, "title": "The corner everyone photographs"},  # 0  (s1) (7.05s)
    {"img": "HERO", **_LB, "title": "The palace hides behind it"},  # 1  (s3) (6.35s)
    {"img": "RESTORED15", **_LB, "title": "One man's ambition: Namazie"},  # 2  (s12) (9.03s)
    {"img": "SIGN19", **_LB, "title": "Opening night: Rio Rita, 1930"},  # 3  (s21) (11.72s)
    {"img": "PEOPLE15", **_LB, "title": "First house built for the talkies"},  # 4  (s23) (12.10s)
    {"img": "FOYER", **_LB, "title": "The family who lived in the lobby"},  # 5  (s43) (10.05s)
    {"img": "DORMANT06", **_LB, "title": "The night the facade fell, 1944"},  # 6  (s52) (8.30s)
    {"img": "PLAZA", **_LB, "title": "Shaw's flagship: ice on the stage"},  # 7  (s59) (18.93s)
    {"img": "SIGN06", **_LB, "title": "The last film: Soldier, 1998"},  # 8  (s72) (8.07s)
    {"img": "XMAS08", **_LB, "title": "Seventeen years asleep"},  # 9  (s74) (6.72s)
    {"img": "BLDG06", **_LB, "title": "Saved by conservation, 2007"},  # 10  (s78) (12.93s)
    {"img": "SIDEENT", **_LB, "title": "Seats that rotate flat in minutes"},  # 11  (s87) (15.50s)
    {"img": "NIGHT23", **_LB, "title": "Classics at Capitol, 2025"},  # 12  (s95) (24.48s)
    {"img": "NIGHT15", **_LB, "title": "The corner that is not the cinema"},  # 13  (s97) (18.45s)
]

SCHEDULE = [
    (0.000, 0), (7.050, 1), (13.400, 2),
    (22.425, 3), (34.150, 4), (46.250, 5),
    (56.300, 6), (64.600, 7), (83.525, 8),
    (91.600, 9), (98.325, 10), (111.250, 11),
    (126.750, 12), (151.225, 13),
]
TOTAL_DURATION = 169.675
TIMING_JSON = "audio/capitol-theatre-the-picture-palace-that-came-back-short.timing.json"

BURN_CAPTIONS = True
CAPTION_FONT_RATIO = 0.032
CAPTION_MAX_WIDTH_FRAC = 0.86
CAPTION_Y_FRAC = 0.70
