"""Short config for the Old Parliament House post - a synopsis re-cut.

Built with: python scripts/build_short_audio.py the-old-parliament-house-the-1827-house-that-was-a-courthouse-an-assembly-and-a-parliament 1,3,15,21,42,49,57,65,68,73,78,81,82
(13 sentences, 170.50s - under the 3-minute
Shorts ceiling with margin, and well over TikTok's
1-minute floor.)

The post's points, and the sentences that carry each:
1. Built in 1827 as a merchant's private house. (s1)
2. A courthouse before the paint was dry, then
   supreme court, assembly and parliament. (s3)
3. Maxwell never spent a night in it. (s15)
4. The first court sitting, 22 May 1828. (s21)
5. The elephant: Chulalongkorn's gift, 1871. (s42)
6. Hancock carves out the Assembly House, 1954. (s49)
7. The first sitting of Parliament, 8 Dec 1965. (s57)
8. The chamber on tape: recorded, not broadcast. (s65)
9. 'Do you want me to replay the tape?', 1986. (s68)
10. The procession to the new Parliament House, 1999. (s73)
11. The restoration kept the chamber intact. (s78)
12. The closing line. (s81, s82)

Compression casualties, noted honestly: the permit
fight and the 999-year lease terms, the purchase-
price dispute, the Supreme Court's return, the
elephant's 1919 move, Marshall's makeshift desk,
the 90-seat stretch, the monument gazette and the
2020 COVID sitting - the spine (house, courthouse,
never lived in, first sitting, elephant, assembly,
parliament, the tape, the walk, the chamber kept,
the closing) is intact.

Every slide is letterboxed and carries its photo
title, as in the main config. All Short titles are
42 characters or under (standing rule, 2026-11-24).
All four THUMBNAIL keys (HERO, THOMSON, ELEPHANT,
CHAMBER) are in IMAGES and used by Short slides.
"""

WIDTH, HEIGHT = 1080, 1920


IMAGES = {
    "HERO": "https://upload.wikimedia.org/wikipedia/commons/d/d4/The_Arts_House%2C_Singapore_%282023%29-L1003662.jpg",
    "THOMSON": "https://upload.wikimedia.org/wikipedia/commons/d/df/Public_Offices%2C_Singapore_by_John_Turnbull_Thomson_1846.jpg",
    "EMPRESS10": "https://upload.wikimedia.org/wikipedia/commons/thumb/a/a8/KITLV_-_79896_-_Kleingrothe%2C_C.J._-_Medan_-_Empress_Place_in_Singapore_-_circa_1910.tif/lossy-page1-1920px-KITLV_-_79896_-_Kleingrothe%2C_C.J._-_Medan_-_Empress_Place_in_Singapore_-_circa_1910.tif.jpg",
    "ELEPHANT": "https://upload.wikimedia.org/wikipedia/commons/5/55/At_Singapore_2023_083_-_Elephant_statue_at_the_Old_Parliament_House%2C_Singapore.jpg",
    "CHAMBER": "https://upload.wikimedia.org/wikipedia/commons/7/79/Former_Parliamentary_Chamber%2C_The_Arts_House_at_the_Old_Parliament%2C_Singapore_-_20151021.jpg",
    "CHAMBER11": "https://upload.wikimedia.org/wikipedia/commons/b/b2/Former_Parliamentary_Chamber%2C_The_Arts_House_at_the_Old_Parliament%2C_Singapore_-_20110407-01.JPG",
    "NEWPARL": "https://upload.wikimedia.org/wikipedia/commons/f/f0/Singapore_Parliament-House-01.jpg",
}

CREDITS = {}

_E = "ease-in-out"
_LB = {"type": "letterbox", "zoom": [1.0, 1.03, 1.06], "pan": [(0.5, 0.5)] * 3, "ease": _E}

SLIDES = [
    {"img": "HERO", **_LB, "title": "Built as a merchant's house, 1827"},  # 0  (s1) (10.47s)
    {"img": "THOMSON", **_LB, "title": "A courthouse before the paint dried"},  # 1  (s3) (16.40s)
    {"img": "EMPRESS10", **_LB, "title": "He never spent a night in it"},  # 2  (s15) (6.58s)
    {"img": "THOMSON", **_LB, "title": "The first court sitting, 1828"},  # 3  (s21) (18.40s)
    {"img": "ELEPHANT", **_LB, "title": "A king's gift: the bronze elephant"},  # 4  (s42) (12.70s)
    {"img": "CHAMBER", **_LB, "title": "The Assembly House opens, 1954"},  # 5  (s49) (12.43s)
    {"img": "CHAMBER11", **_LB, "title": "Parliament's first sitting, 1965"},  # 6  (s57) (18.23s)
    {"img": "CHAMBER", **_LB, "title": "Recorded, but not broadcast"},  # 7  (s65) (15.30s)
    {"img": "CHAMBER11", **_LB, "title": "Replay the tape, 1986"},  # 8  (s68) (8.28s)
    {"img": "NEWPARL", **_LB, "title": "The walk next door, 1999"},  # 9  (s73) (21.25s)
    {"img": "CHAMBER", **_LB, "title": "The chamber, kept intact"},  # 10  (s78) (13.45s)
    {"img": "HERO", **_LB, "title": "A home he never lived in"},  # 11  (s81) (9.07s)
    {"img": "ELEPHANT", **_LB, "title": "The elephant is on duty"},  # 12  (s82) (7.95s)
]

SCHEDULE = [
    (0.000, 0), (10.475, 1), (26.875, 2),
    (33.450, 3), (51.850, 4), (64.550, 5),
    (76.975, 6), (95.200, 7), (110.500, 8),
    (118.775, 9), (140.025, 10), (153.475, 11),
    (162.550, 12),
]
TOTAL_DURATION = 170.500
TIMING_JSON = "audio/the-old-parliament-house-the-1827-house-that-was-a-courthouse-an-assembly-and-a-parliament-short.timing.json"

BURN_CAPTIONS = True
CAPTION_FONT_RATIO = 0.032
CAPTION_MAX_WIDTH_FRAC = 0.86
CAPTION_Y_FRAC = 0.70
