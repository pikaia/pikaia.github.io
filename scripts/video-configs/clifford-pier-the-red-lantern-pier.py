"""Video config for the Clifford Pier post.

The pool is the post and gallery's twenty pictures:
Johnston's Pier c. 1900 and the old Collyer Quay,
the new pier in the 1930s, the roadstead in 1962,
the pier in its last working months (December 2005:
facade, jetty, waiting hall, hall to the sea end,
boarding steps), the conservation works of 2007,
the restaurant hall today, and the Marina South
Pier that replaced it.

Named-place audit: Johnston's Pier's own photographs
run under the Johnston's sentences; the Collyer Quay
views under the quay sentences of their eras; the
December 2005 set under the working-pier and last-
months sentences (the boarding-steps frame, with the
red lantern-style lamps on its wall, carries the red
lamp sentences s3-4 and the lights-transfer sentence
s19); the Marina South Pier photographs run only
under the sentences that name Marina South Pier
(s43-47); the restaurant interiors only under the
restaurant sentences (s50-51). The 1940 portrait of
two officials at the pier runs under the February
1942 evacuation sentence s28 - it is a 1940 frame,
the closest people-at-the-pier photograph in the
pool. No graphic slides, so nothing is letterboxed
in this config.

44 slides, 638.40s. Longest dwell 35.58s (slide 7,
the royalty sentence s11, a single sentence that
cannot be split at a sentence boundary); no other
slide reaches 23s. Narration: Kokoro with the
OpenVoice clone. Pronunciation: 10 overrides and
the "Edward VIII" expansion filed 2026-11-29, NOT
ear-verified yet. AVATAR: first and last 30s,
cartoon with motion.
"""


IMAGES = {
    "HERO71": "https://upload.wikimedia.org/wikipedia/commons/9/9d/545a_Singapore_1971_%2851316139004%29.jpg",
    "JOHNSTON": "https://upload.wikimedia.org/wikipedia/commons/5/5c/KITLV_-_50211_-_Lambert_%26_Co.%2C_G.R._-_Singapore_-_Johnston%27s_Pier_Singapore_-_circa_1900.jpg",
    "NEWPIER": "https://upload.wikimedia.org/wikipedia/commons/thumb/9/96/KITLV_A1112_-_Haven_van_Singapore%2C_KITLV_142600.tiff/lossy-page1-1920px-KITLV_A1112_-_Haven_van_Singapore%2C_KITLV_142600.tiff.jpg",
    "ROADSTEAD": "https://upload.wikimedia.org/wikipedia/commons/7/7a/Singapore_roadstead_1962.jpg",
    "HALL05": "https://upload.wikimedia.org/wikipedia/commons/6/61/Clifford_Pier_4%2C_Dec_05.JPG",
    "STEPS05": "https://upload.wikimedia.org/wikipedia/commons/8/8f/Clifford_Pier_6%2C_Dec_05.JPG",
    "MSP06": "https://upload.wikimedia.org/wikipedia/commons/3/3a/Marina_South_Pier_4.JPG",
    "REST18": "https://upload.wikimedia.org/wikipedia/commons/7/7a/The_Clifford_Pier_restaurant_at_The_Fullerton_Bay_Hotel_Singapore.jpg",
    "PIER11": "https://upload.wikimedia.org/wikipedia/commons/2/29/Singapore_-_Clifford_Pier_0001.jpg",
    "JOHNQUAY": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/30/KITLV_-_1404880_-_Singapore._Johnstons_Pier_and_Collyer_Quay_-_1895-1908.tif/lossy-page1-1920px-KITLV_-_1404880_-_Singapore._Johnstons_Pier_and_Collyer_Quay_-_1895-1908.tif.jpg",
    "QUAY10": "https://upload.wikimedia.org/wikipedia/commons/4/4b/Collyer_Quay%2C_Singapore_postcard.jpg",
    "QUAY65": "https://upload.wikimedia.org/wikipedia/commons/6/65/Collyer_Quay_February_1965_01.jpg",
    "OFFICIALS40": "https://upload.wikimedia.org/wikipedia/commons/c/cb/Mr._R._E._Turnbull_and_Capt._Gwyn_photographed_at_Clifford_Pier_in_1940.jpg",
    "FACADE05": "https://upload.wikimedia.org/wikipedia/commons/e/e1/Clifford_Pier%2C_Dec_05.JPG",
    "JETTY05": "https://upload.wikimedia.org/wikipedia/commons/8/86/Clifford_Pier_2%2C_Dec_05.JPG",
    "HALLSEA05": "https://upload.wikimedia.org/wikipedia/commons/7/71/Clifford_Pier_5%2C_Dec_05.JPG",
    "CONSERV07": "https://upload.wikimedia.org/wikipedia/commons/0/08/CliffordPier-construction-Singapore-20071207.jpg",
    "REST21": "https://upload.wikimedia.org/wikipedia/commons/d/d9/Clifford_Pier%2C_The_Fullerton_Bay_Hotel%2C_Singapore%2C_2021.jpg",
    "NIGHT09": "https://upload.wikimedia.org/wikipedia/commons/a/ac/Clifford_Pier%2C_Singapore_%283405554439%29.jpg",
    "MRT14": "https://upload.wikimedia.org/wikipedia/commons/7/7b/Marina_South_Pier_Station.JPG",
}

# Every image is captioned in the post or its gallery.
CREDITS = {}

# The channel's 2x2 thumbnail grid, in story order:
# the predecessor pier, the working pier in 1971,
# its hall in 2005, and the same hall today.
THUMBNAIL = [
    {"img": "JOHNSTON", "pan": (0.5, 0.5)},
    {"img": "HERO71", "pan": (0.5, 0.5)},
    {"img": "HALL05", "pan": (0.5, 0.5)},
    {"img": "REST18", "pan": (0.5, 0.5)},
]

_E = "ease-in-out"

SLIDES = [
    {"img": "HERO71", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Clifford Pier, 1971"},  # 0  (s0-1) (8.97s)
    {"img": "JOHNQUAY", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Johnston's Pier and Collyer Quay"},  # 1  (s2) (14.38s)
    {"img": "STEPS05", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The red lanterns"},  # 2  (s3-4) (18.45s)
    {"img": "PIER11", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The pier today"},  # 3  (s5-6) (10.77s)
    {"img": "JOHNSTON", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Johnston's Pier, c. 1900"},  # 4  (s7) (13.03s)
    {"img": "QUAY10", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Collyer Quay, c. 1910"},  # 5  (s8) (9.15s)
    {"img": "JOHNQUAY", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The chief landing place"},  # 6  (s9-10) (17.62s)
    {"img": "JOHNSTON", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Royalty at the pier"},  # 7  (s11) (35.58s)
    {"img": "ROADSTEAD", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The roadstead, 1962"},  # 8  (s12-13) (10.75s)
    {"img": "JOHNSTON", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The old pier wears out"},  # 9  (s14) (6.78s)
    {"img": "QUAY10", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Collyer Quay, c. 1910"},  # 10  (s15) (14.43s)
    {"img": "NEWPIER", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The new pier, 1930s"},  # 11  (s16) (13.93s)
    {"img": "FACADE05", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The name on the pier"},  # 12  (s17-18) (19.30s)
    {"img": "STEPS05", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The lights move house"},  # 13  (s19) (10.93s)
    {"img": "JOHNQUAY", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Demolition, 1935"},  # 14  (s20) (7.45s)
    {"img": "NEWPIER", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Ward's new pier"},  # 15  (s21) (9.45s)
    {"img": "HALLSEA05", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Inside the great hall"},  # 16  (s22) (16.02s)
    {"img": "FACADE05", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The entrance front, 2005"},  # 17  (s23) (9.80s)
    {"img": "ROADSTEAD", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Ships in the roadstead"},  # 18  (s24-25) (13.23s)
    {"img": "HALL05", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The waiting hall, 2005"},  # 19  (s26) (15.50s)
    {"img": "QUAY65", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Collyer Quay, 1965"},  # 20  (s27) (15.95s)
    {"img": "OFFICIALS40", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "At the pier, 1940"},  # 21  (s28) (22.52s)
    {"img": "NEWPIER", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The pier as built, 1930s"},  # 22  (s29) (14.22s)
    {"img": "HERO71", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Heyday: the pier in 1971"},  # 23  (s30) (22.48s)
    {"img": "ROADSTEAD", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Launches in the roadstead"},  # 24  (s31-32) (19.45s)
    {"img": "HALL05", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Inside the hall, 2005"},  # 25  (s33) (16.18s)
    {"img": "FACADE05", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The pier front, 2005"},  # 26  (s34) (22.45s)
    {"img": "HALLSEA05", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Toward the boarding gates"},  # 27  (s35) (9.53s)
    {"img": "JETTY05", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The outer jetty, 2005"},  # 28  (s36) (17.52s)
    {"img": "ROADSTEAD", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The roadstead, 1962"},  # 29  (s37) (10.95s)
    {"img": "STEPS05", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The boarding steps, 2005"},  # 30  (s38-39) (14.93s)
    {"img": "JETTY05", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The jetty, December 2005"},  # 31  (s40) (11.07s)
    {"img": "HALL05", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The working hall, 2005"},  # 32  (s41) (14.72s)
    {"img": "FACADE05", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The facade, December 2005"},  # 33  (s42) (16.90s)
    {"img": "MSP06", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Marina South Pier, 2006"},  # 34  (s43-44) (14.77s)
    {"img": "MRT14", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Marina South Pier station, 2014"},  # 35  (s45) (11.45s)
    {"img": "JETTY05", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The last months, 2005"},  # 36  (s46) (13.82s)
    {"img": "FACADE05", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Crossing, 2006"},  # 37  (s47) (12.15s)
    {"img": "CONSERV07", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Under conservation, 2007"},  # 38  (s48-49) (21.83s)
    {"img": "REST21", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The restaurant, 2021"},  # 39  (s50) (20.70s)
    {"img": "REST18", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The hall today, 2018"},  # 40  (s51) (12.35s)
    {"img": "HALL05", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The hall in 2005"},  # 41  (s52) (10.65s)
    {"img": "NIGHT09", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The pier at night, 2009"},  # 42  (s53) (8.12s)
    {"img": "HERO71", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The red lantern pier"},  # 43  (s54) (8.18s)
]

SCHEDULE = [
    (0.000, 0), (8.975, 1), (23.350, 2),
    (41.800, 3), (52.575, 4), (65.600, 5),
    (74.750, 6), (92.375, 7), (127.950, 8),
    (138.700, 9), (145.475, 10), (159.900, 11),
    (173.825, 12), (193.125, 13), (204.050, 14),
    (211.500, 15), (220.950, 16), (236.975, 17),
    (246.775, 18), (260.000, 19), (275.500, 20),
    (291.450, 21), (313.975, 22), (328.200, 23),
    (350.675, 24), (370.125, 25), (386.300, 26),
    (408.750, 27), (418.275, 28), (435.800, 29),
    (446.750, 30), (461.675, 31), (472.750, 32),
    (487.475, 33), (504.375, 34), (519.150, 35),
    (530.600, 36), (544.425, 37), (556.575, 38),
    (578.400, 39), (599.100, 40), (611.450, 41),
    (622.100, 42), (630.225, 43)
]
TOTAL_DURATION = 638.400
TIMING_JSON = "audio/clifford-pier-the-red-lantern-pier.timing.json"

AVATAR = {"ranges": [(0, 30), (-30, None)], "motion": True}
