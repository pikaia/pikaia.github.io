"""Short config for the Clifford Pier post - a synopsis re-cut.

Built with: python scripts/build_short_audio.py clifford-pier-the-red-lantern-pier 2,4,7,16,18,28,32,38,41,46,51,54
(12 sentences, 164.35s - under the 3-minute
Shorts ceiling with margin, and well over TikTok's
1-minute floor.)

The post's points, and the sentences that carry each:
1. One address: kings, governors and immigrants at
   the same landing steps. (s2)
2. The red lamp, and the name it gave the harbour. (s4)
3. Johnston's Pier, completed 1856. (s7)
4. The new pier opens, 3 June 1933, named for
   Sir Hugh Clifford. (s16)
5. The boycott over the lost Johnston name. (s18)
6. February 1942: the front door becomes an exit. (s28)
7. The gateway to the Southern Islands. (s32)
8. Png Ah Geok, the last boatman. (s38)
9. Sampan to bumboat to his own launch. (s41)
10. The last bumboat leaves, 1 April 2006. (s46)
11. The hall today: dinner where the queues were. (s51)
12. The closing line: remembered by a lamp. (s54)

Compression casualties, noted honestly: the crane
and the pier-keeper, the royalty list (carried in
one word of s2, "kings"), the column-free hall as a
sentence (the arches are on screen throughout), the
immigrant processing, the sea sports, the mall years
and the revolving restaurant, the seedier decades,
the 1935 demolition, the conservation gazette and
the restaurants' names - the spine (one address, the
lamp, the first pier, the opening, the boycott, the
war, the gateway, the boatman, the closure, the hall
today, the lamp again) is intact.

Every slide is letterboxed and carries its photo title,
as in the main config. All Short titles are 42 characters
or under (standing rule, 2026-11-24). All four THUMBNAIL
keys (JOHNSTON, HERO71, HALL05, REST18) are in IMAGES;
HERO71 is not used by a Short slide and is present for
the thumbnail grid (step 8.3).
"""

WIDTH, HEIGHT = 1080, 1920


IMAGES = {
    "JOHNQUAY": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/30/KITLV_-_1404880_-_Singapore._Johnstons_Pier_and_Collyer_Quay_-_1895-1908.tif/lossy-page1-1920px-KITLV_-_1404880_-_Singapore._Johnstons_Pier_and_Collyer_Quay_-_1895-1908.tif.jpg",
    "STEPS05": "https://upload.wikimedia.org/wikipedia/commons/8/8f/Clifford_Pier_6%2C_Dec_05.JPG",
    "JOHNSTON": "https://upload.wikimedia.org/wikipedia/commons/5/5c/KITLV_-_50211_-_Lambert_%26_Co.%2C_G.R._-_Singapore_-_Johnston%27s_Pier_Singapore_-_circa_1900.jpg",
    "NEWPIER": "https://upload.wikimedia.org/wikipedia/commons/thumb/9/96/KITLV_A1112_-_Haven_van_Singapore%2C_KITLV_142600.tiff/lossy-page1-1920px-KITLV_A1112_-_Haven_van_Singapore%2C_KITLV_142600.tiff.jpg",
    "FACADE05": "https://upload.wikimedia.org/wikipedia/commons/e/e1/Clifford_Pier%2C_Dec_05.JPG",
    "OFFICIALS40": "https://upload.wikimedia.org/wikipedia/commons/c/cb/Mr._R._E._Turnbull_and_Capt._Gwyn_photographed_at_Clifford_Pier_in_1940.jpg",
    "ROADSTEAD": "https://upload.wikimedia.org/wikipedia/commons/7/7a/Singapore_roadstead_1962.jpg",
    "JETTY05": "https://upload.wikimedia.org/wikipedia/commons/8/86/Clifford_Pier_2%2C_Dec_05.JPG",
    "HALL05": "https://upload.wikimedia.org/wikipedia/commons/6/61/Clifford_Pier_4%2C_Dec_05.JPG",
    "MSP06": "https://upload.wikimedia.org/wikipedia/commons/3/3a/Marina_South_Pier_4.JPG",
    "REST18": "https://upload.wikimedia.org/wikipedia/commons/7/7a/The_Clifford_Pier_restaurant_at_The_Fullerton_Bay_Hotel_Singapore.jpg",
    "NIGHT09": "https://upload.wikimedia.org/wikipedia/commons/a/ac/Clifford_Pier%2C_Singapore_%283405554439%29.jpg",
    "HERO71": "https://upload.wikimedia.org/wikipedia/commons/9/9d/545a_Singapore_1971_%2851316139004%29.jpg",
}

CREDITS = {}

_E = "ease-in-out"
_LB = {"type": "letterbox", "zoom": [1.0, 1.03, 1.06], "pan": [(0.5, 0.5)] * 3, "ease": _E}

SLIDES = [
    {"img": "JOHNQUAY", **_LB, "title": "The landing steps, Collyer Quay"},  # 0  (s2) (14.38s)
    {"img": "STEPS05", **_LB, "title": "The red lamp harbour"},  # 1  (s4) (14.45s)
    {"img": "JOHNSTON", **_LB, "title": "Johnston's Pier, 1856"},  # 2  (s7) (13.03s)
    {"img": "NEWPIER", **_LB, "title": "Clifford Pier opens, 1933"},  # 3  (s16) (13.93s)
    {"img": "FACADE05", **_LB, "title": "A boycott over a name"},  # 4  (s18) (16.40s)
    {"img": "OFFICIALS40", **_LB, "title": "February 1942: the exit"},  # 5  (s28) (22.52s)
    {"img": "ROADSTEAD", **_LB, "title": "Gateway to the islands"},  # 6  (s32) (15.32s)
    {"img": "JETTY05", **_LB, "title": "The last boatman"},  # 7  (s38) (5.25s)
    {"img": "HALL05", **_LB, "title": "Sampan to motor launch"},  # 8  (s41) (14.72s)
    {"img": "MSP06", **_LB, "title": "The last bumboat, 2006"},  # 9  (s46) (13.82s)
    {"img": "REST18", **_LB, "title": "The hall today"},  # 10  (s51) (12.35s)
    {"img": "NIGHT09", **_LB, "title": "Remembered by a lamp"},  # 11  (s54) (8.18s)
]

SCHEDULE = [
    (0.000, 0), (14.375, 1), (28.825, 2),
    (41.850, 3), (55.775, 4), (72.175, 5),
    (94.700, 6), (110.025, 7), (115.275, 8),
    (130.000, 9), (143.825, 10), (156.175, 11)
]
TOTAL_DURATION = 164.350
TIMING_JSON = "audio/clifford-pier-the-red-lantern-pier-short.timing.json"

BURN_CAPTIONS = True
CAPTION_FONT_RATIO = 0.032
CAPTION_MAX_WIDTH_FRAC = 0.86
CAPTION_Y_FRAC = 0.70
