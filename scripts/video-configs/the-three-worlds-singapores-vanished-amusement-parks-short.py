"""Short config for the Three Worlds post - a synopsis re-cut.

Built with: python scripts/build_short_audio.py the-three-worlds-singapores-vanished-amusement-parks 1,12,16,20,26,43,48,57,73,78,82,85
(12 sentences, 164.68s - under the 3-minute
Shorts ceiling with margin, and well over TikTok's
1-minute floor.)

The post's points, and the sentences that carry each:
1. A World was Singapore's night out. (s1)
2. Everything under one fence. (s12)
3. New World, the first World, 1923. (s16)
4. The firsts: the first public cabaret, 1929. (s20)
5. Getai began at New World. (s26)
6. Great World's glamour: the 1958 reopening. (s43)
7. Happy World, the Shaws' rival. (s48)
8. The Happy Free School, 1946. (s57)
9. Television, the death blow. (s73)
10. What remains: the gate at City Green. (s78)
11. Wonderland, the Kallang coda. (s82)
12. The closing line: the bargain remade. (s85)

Compression casualties, noted honestly: the prices and
the 50,000 crowds, the Shanghai model, Great World's
founding and Ghost Train, the stadium and the Thomas
Cup, the fires, the war years, the Gay World renaming,
and the mall, MRT and hotel afterlives beyond the gate
- the spine (night out, range, the first World, the
firsts, getai, Great World's glamour, the rival, the
school, television, the gate, Wonderland, the closing)
is intact.

Every slide is letterboxed and carries its photo title,
as in the main config. All Short titles are 42 characters
or under (standing rule, 2026-11-24). All four THUMBNAIL
keys (NW49, GW50, HW40, NWGATE) are in IMAGES and all
four are used by Short slides.
"""

WIDTH, HEIGHT = 1080, 1920


IMAGES = {
    "NW49": "https://upload.wikimedia.org/wikipedia/commons/0/0b/New_World_Amusement_Park.jpg",
    "SUNGEI": "https://upload.wikimedia.org/wikipedia/commons/a/a4/Sungei_Road_Thieves_Market_Singapore._%288069648206%29.jpg",
    "GW50": "https://upload.wikimedia.org/wikipedia/commons/7/70/Great_World_Amusement_Park.jpg",
    "HW40": "https://upload.wikimedia.org/wikipedia/commons/d/d9/Happy_World_Amusement_Park.jpg",
    "SHOPH": "https://upload.wikimedia.org/wikipedia/commons/1/16/Geylang_Road_Shophouses.jpg",
    "MALL25": "https://upload.wikimedia.org/wikipedia/commons/4/41/City_Square_Mall_at_night%2C_Singapore%2C_December_2025.jpg",
    "NWGATE": "https://upload.wikimedia.org/wikipedia/commons/7/7e/New_World_Gateway_-Singapore%2C_2010.jpg",
    "AIRPORT": "https://upload.wikimedia.org/wikipedia/commons/a/af/Former_People%27s_Association_headquarters_at_old_Kallang_Airport%2C_Singapore.jpg",
}

CREDITS = {}

_E = "ease-in-out"
_LB = {"type": "letterbox", "zoom": [1.0, 1.03, 1.06], "pan": [(0.5, 0.5)] * 3, "ease": _E}

SLIDES = [
    {"img": "NW49", **_LB, "title": "A World was the night out"},  # 0  (s1) (4.95s)
    {"img": "SUNGEI", **_LB, "title": "Everything under one fence"},  # 1  (s12) (17.65s)
    {"img": "NW49", **_LB, "title": "New World opens, 1923"},  # 2  (s16) (19.73s)
    {"img": "NW49", **_LB, "title": "The first public cabaret, 1929"},  # 3  (s20) (12.25s)
    {"img": "NW49", **_LB, "title": "Where getai began"},  # 4  (s26) (15.22s)
    {"img": "GW50", **_LB, "title": "Elizabeth Taylor, 1958"},  # 5  (s43) (10.10s)
    {"img": "HW40", **_LB, "title": "The rival: Happy World"},  # 6  (s48) (6.38s)
    {"img": "SHOPH", **_LB, "title": "The cabaret women's school"},  # 7  (s57) (17.30s)
    {"img": "MALL25", **_LB, "title": "Television, the death blow"},  # 8  (s73) (21.25s)
    {"img": "NWGATE", **_LB, "title": "The gate still stands"},  # 9  (s78) (14.28s)
    {"img": "AIRPORT", **_LB, "title": "Wonderland, 1969"},  # 10  (s82) (17.43s)
    {"img": "NWGATE", **_LB, "title": "Three fences, three names"},  # 11  (s85) (8.15s)
]

SCHEDULE = [
    (0.000, 0), (4.950, 1), (22.600, 2),
    (42.325, 3), (54.575, 4), (69.800, 5),
    (79.900, 6), (86.275, 7), (103.575, 8),
    (124.825, 9), (139.100, 10), (156.525, 11)
]
TOTAL_DURATION = 164.675
TIMING_JSON = "audio/the-three-worlds-singapores-vanished-amusement-parks-short.timing.json"

BURN_CAPTIONS = True
CAPTION_FONT_RATIO = 0.032
CAPTION_MAX_WIDTH_FRAC = 0.86
CAPTION_Y_FRAC = 0.70
