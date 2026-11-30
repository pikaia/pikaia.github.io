"""Short config for the Pulau Sekudu post - a synopsis re-cut.

Built with: python scripts/build_short_audio.py pulau-sekudu-the-frog-island-nobody-can-visit 2,3,18,20,21,32,37,42,50,56,58,62,68,74,81
(15 sentences, 144.60s - under the 3-minute
Shorts ceiling with margin, and well over TikTok's
1-minute floor.)

The post's points, and the sentences that carry each:
1. The island across the water, opposite the
   visitor centre. (s2)
2. The frog island nobody can visit. (s3)
3. The race and its forfeit: turn to stone. (s18)
4. The frog became Pulau Sekudu. (s20)
5. The pig and elephant became Ubin. (s21)
6. The older name: Batu Kodok, the Toad's Rock.
   (s32)
7. The frog rock is real; somebody drew its eyes.
   (s37)
8. A rock of rounded granite. (s42)
9. Inside the 2001 reprieve. (s50)
10. A deep channel: boat only, even at low tide.
    (s56)
11. Off limits since 2007. (s58)
12. Only the survey teams land, by boat and
    staircase. (s62)
13. Knobbly sea stars, the island's signature.
    (s68)
14. The 2024 alarms passed it by. (s74)
15. The closing line. (s81)

Compression casualties, noted honestly: the
size-figure gap, the legend's variants, the drawn
frog's unknown artist, the dugong trails and the
sponge gardens' bad years, and the nets and traps -
the spine (the view, the race, the name, the rock,
the rescue, the channel, the closure, the surveys,
the closing) is intact.

Every slide is letterboxed and carries its photo
title, as in the main config. All Short titles are
42 characters or under (standing rule, 2026-11-24).
All four THUMBNAIL keys (PANO07, MAP1945, BOULDERS15,
GOLDEN09) are in IMAGES and each is used by a slide.
"""

WIDTH, HEIGHT = 1080, 1920


IMAGES = {
    "ISLET08": "https://upload.wikimedia.org/wikipedia/commons/0/05/Pulau_Sekudu_08Jul.jpg",
    "JETTY15": "https://upload.wikimedia.org/wikipedia/commons/f/f2/Singapore_Pulau_Ubin_Chek_Jawa_10.jpg",
    "MAP1945": "https://upload.wikimedia.org/wikipedia/commons/d/dc/P_Ubin_1945_map.jpg",
    "BOULDERS15": "https://upload.wikimedia.org/wikipedia/commons/0/0f/Singapore_Pulau_Ubin_Chek_Jawa_20.jpg",
    "PANO07": "https://upload.wikimedia.org/wikipedia/commons/4/4c/Pulau_Sekudu%2C_Aug_07.jpg",
    "GRANITE15": "https://upload.wikimedia.org/wikipedia/commons/6/6d/Singapore_Pulau_Ubin_Chek_Jawa_06.jpg",
    "BOARDWALK15": "https://upload.wikimedia.org/wikipedia/commons/5/51/Coastal_boardwalk_at_Chek_Jawa_-_panoramio_%281%29.jpg",
    "DISTANT07": "https://upload.wikimedia.org/wikipedia/commons/f/ff/Pulau_Sekudu_2%2C_Aug_07.jpg",
    "MUDFLAT07": "https://upload.wikimedia.org/wikipedia/commons/1/12/Chek_Jawa_14%2C_Aug_07.JPG",
    "SEA15": "https://upload.wikimedia.org/wikipedia/commons/1/11/Coastal_boardwalk_at_Chek_Jawa_-_panoramio.jpg",
    "SEAGRASS15": "https://upload.wikimedia.org/wikipedia/commons/b/b2/Singapore_Pulau_Ubin_Chek_Jawa_50.jpg",
    "TOWERVIEW15": "https://upload.wikimedia.org/wikipedia/commons/d/d1/Singapore_Pulau_Ubin_Chek_Jawa_77.jpg",
    "GOLDEN09": "https://upload.wikimedia.org/wikipedia/commons/a/a8/Chek_Jawa%2C_Singapore_%283940295137%29.jpg"
}

CREDITS = {}

_E = "ease-in-out"
_LB = {"type": "letterbox", "zoom": [1.0, 1.03, 1.06], "pan": [(0.5, 0.5)] * 3, "ease": _E}

SLIDES = [
    {"img": "ISLET08", **_LB, "title": "Opposite the visitor centre"},  # 0  (s2) (12.18s)
    {"img": "JETTY15", **_LB, "title": "The frog island"},  # 1  (s3) (7.03s)
    {"img": "MAP1945", **_LB, "title": "The forfeit: turn to stone"},  # 2  (s18) (9.82s)
    {"img": "BOULDERS15", **_LB, "title": "The frog became Sekudu"},  # 3  (s20) (5.28s)
    {"img": "PANO07", **_LB, "title": "The pig and elephant: Ubin"},  # 4  (s21) (7.03s)
    {"img": "GRANITE15", **_LB, "title": "Batu Kodok, the Toad's Rock"},  # 5  (s32) (12.90s)
    {"img": "ISLET08", **_LB, "title": "Eyes and a mouth, drawn on"},  # 6  (s37) (12.12s)
    {"img": "BOARDWALK15", **_LB, "title": "Rounded granite boulders"},  # 7  (s42) (9.72s)
    {"img": "DISTANT07", **_LB, "title": "Inside the 2001 reprieve"},  # 8  (s50) (4.05s)
    {"img": "MUDFLAT07", **_LB, "title": "A deep channel: boat only"},  # 9  (s56) (8.93s)
    {"img": "JETTY15", **_LB, "title": "Off limits since 2007"},  # 10  (s58) (4.33s)
    {"img": "SEA15", **_LB, "title": "The survey teams land by boat"},  # 11  (s62) (16.55s)
    {"img": "SEAGRASS15", **_LB, "title": "Knobbly sea stars"},  # 12  (s68) (10.97s)
    {"img": "TOWERVIEW15", **_LB, "title": "Unscathed in 2024"},  # 13  (s74) (10.35s)
    {"img": "GOLDEN09", **_LB, "title": "The frog that lost the race"},  # 14  (s81) (13.35s)
]

SCHEDULE = [
    (0.000, 0), (12.175, 1), (19.200, 2),
    (29.025, 3), (34.300, 4), (41.325, 5),
    (54.225, 6), (66.350, 7), (76.075, 8),
    (80.125, 9), (89.050, 10), (93.375, 11),
    (109.925, 12), (120.900, 13), (131.250, 14),
]
TOTAL_DURATION = 144.600
TIMING_JSON = "audio/pulau-sekudu-the-frog-island-nobody-can-visit-short.timing.json"

BURN_CAPTIONS = True
CAPTION_FONT_RATIO = 0.032
CAPTION_MAX_WIDTH_FRAC = 0.86
CAPTION_Y_FRAC = 0.70
