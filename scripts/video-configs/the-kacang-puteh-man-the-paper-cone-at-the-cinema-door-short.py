"""Short config for the Kacang Puteh Man post - a synopsis re-cut.

Built with: python scripts/build_short_audio.py the-kacang-puteh-man-the-paper-cone-at-the-cinema-door 0,2,5,22,24,35,36,45,48,53,59,74,77
(13 sentences, 156.07s - under the 3-minute
Shorts ceiling with margin, and well over TikTok's
1-minute floor.)

The post's points, and the sentences that carry each:
1. The cone at the cinema door. (s2)
2. The name: white beans. (s5)
3. The cinemas sold no snacks. (s22)
4. Concessions arrived only in the 1990s. (s24)
5. Two hundred sellers at the peak. (s35)
6. The head-tray men. (s36)
7. Street licences stopped in 1978. (s45)
8. Decline by retirement. (s48)
9. Moorthy, third generation. (s53)
10. The move to Toa Payoh. (s59)
11. The cone survives. (s74)
12. The closing line: one kiosk. (s77)

Compression casualties, noted honestly: the tray's full
contents and the 5 a.m. sand-frying, the prices across
the decades, the 1974 fines and the 1985 debate, Nagappan
at the same pitch in 2005, the pandemic borrowing and the
rent-free reprieves in detail, the 2013 stamp and the
2019 cinema promotion - the spine (cone, name, no-snack
cinemas, concessions, peak, head-tray, licence stop,
retirement, Moorthy, Toa Payoh, survival) is intact.

Every slide is letterboxed and carries its photo title,
as in the main config. All Short titles are 42 characters
or under (standing rule, 2026-11-24). All four THUMBNAIL
keys (CATHAYNIGHT, LOVESG, BRUSH65, PEACE14) are in
IMAGES and all four are used by Short slides.
"""

WIDTH, HEIGHT = 1080, 1920

IMAGES = {
    "CATHAYNIGHT": "https://upload.wikimedia.org/wikipedia/commons/8/8c/The_Cathay-night-2009-09-02.jpg",
    "LOVESG": "https://upload.wikimedia.org/wikipedia/commons/6/6d/Love_kacang_puteh.jpg",
    "CHANA": "https://upload.wikimedia.org/wikipedia/commons/e/e2/Kabuli_Chana.jpg",
    "CATHAYDAY": "https://upload.wikimedia.org/wikipedia/commons/c/c2/The_Cathay-day-2009-09-02.jpg",
    "POPCORN": "https://upload.wikimedia.org/wikipedia/commons/f/f9/Popcorn_stall_at_a_Lantern_Festival_celebration_organized_by_the_Yew_Lian_Park_Residents%27_Association%2C_Singapore_-_200609.jpg",
    "BRUSH65": "https://upload.wikimedia.org/wikipedia/commons/2/2b/Brush_and_basket_street_vendor_Singapore_1965.jpg",
    "PLYING14": "https://upload.wikimedia.org/wikipedia/commons/7/71/Souvenir_of_Singapore%2C_1914_-_Plate_08_-_Plying_Restaurant.jpg",
    "STREET92": "https://upload.wikimedia.org/wikipedia/commons/f/f5/Singaporestreet1992.jpg",
    "QUEENSTOWN": "https://upload.wikimedia.org/wikipedia/commons/f/fd/Former_Queenstown_Cinema.JPG",
    "PEACE14": "https://upload.wikimedia.org/wikipedia/commons/1/16/Peace_Centre%2C_Singapore.jpg",
    "PEACEOUT": "https://upload.wikimedia.org/wikipedia/commons/b/b7/PeaceOut_at_Peace_Centre.jpg",
    "MURUKKU3": "https://upload.wikimedia.org/wikipedia/commons/f/fb/Murukku-3kinds-MCB.jpg",
}

CREDITS = {}

_E = "ease-in-out"
_LB = {"type": "letterbox", "zoom": [1.0, 1.03, 1.06], "pan": [(0.5, 0.5)] * 3, "ease": _E}

SLIDES = [
    {"img": "CATHAYNIGHT", **_LB, "title": "The paper cone at the cinema door"},  # 0  (s0) (4.72s)
    {"img": "LOVESG", **_LB, "title": "Scooped into a paper cone"},  # 1  (s2) (15.50s)
    {"img": "CHANA", **_LB, "title": "Kacang puteh means white beans"},  # 2  (s5) (8.35s)
    {"img": "CATHAYDAY", **_LB, "title": "The cinemas sold no snacks"},  # 3  (s22) (8.25s)
    {"img": "POPCORN", **_LB, "title": "Concessions came in the 1990s"},  # 4  (s24) (18.45s)
    {"img": "BRUSH65", **_LB, "title": "Two hundred sellers at the peak"},  # 5  (s35) (6.50s)
    {"img": "PLYING14", **_LB, "title": "Trays balanced on their heads"},  # 6  (s36) (17.25s)
    {"img": "STREET92", **_LB, "title": "Street licences stopped in 1978"},  # 7  (s45) (17.98s)
    {"img": "QUEENSTOWN", **_LB, "title": "The young showed little interest"},  # 8  (s48) (15.68s)
    {"img": "PEACE14", **_LB, "title": "Moorthy, third generation"},  # 9  (s53) (15.60s)
    {"img": "PEACEOUT", **_LB, "title": "Now a kiosk at Toa Payoh"},  # 10  (s59) (14.03s)
    {"img": "MURUKKU3", **_LB, "title": "The cone survives"},  # 11  (s74) (7.55s)
    {"img": "CATHAYNIGHT", **_LB, "title": "One kiosk still folds the cone"},  # 12  (s77) (6.22s)
]

SCHEDULE = [
    (0.000, 0), (4.725, 1), (20.225, 2),
    (28.575, 3), (36.825, 4), (55.275, 5),
    (61.775, 6), (79.025, 7), (97.000, 8),
    (112.675, 9), (128.275, 10), (142.300, 11),
    (149.850, 12)
]
TOTAL_DURATION = 156.075
TIMING_JSON = "audio/the-kacang-puteh-man-the-paper-cone-at-the-cinema-door-short.timing.json"

BURN_CAPTIONS = True
CAPTION_FONT_RATIO = 0.032
CAPTION_MAX_WIDTH_FRAC = 0.86
CAPTION_Y_FRAC = 0.70
