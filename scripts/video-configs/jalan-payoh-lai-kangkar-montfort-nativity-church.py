"""Video config for the Jalan Payoh Lai / Kangkar post's Watch widget /
main video.

Redo (2026-12-03): narration re-voiced with Chris's OpenVoice clone
(generate_narration.py --clone openvoice) and the avatar track added;
slide schedule rebaked on the new timing (399.0s, 51 sentences - the
clone conversion holds the Kokoro timeline, so sentence offsets moved
by at most a tenth of a second). Five December 2026 photographs by
Jonathan Chow join the set: the church's nave (slide 5), its front with
the statue (slide 19), the Advent aisle (slide 20), the statue against
the tower (slide 21) and the Hougang Heritage Trail board (slide 22) -
the church as it stands today, closing the story the archive photos
open. Slide 1 is still the route-walk: watch_video_lib renders a black
segment (28.475-55.675s, exactly 27.2s as before) and the clip from
render_route_clip.py is spliced over it after the render.

The Chancery Archives photographs carry mandatory credit lines - see
CREDITS; stage_youtube_text.py puts them in the description. The three
small Mary and Joseph Lee photos plus the Maistre carte-de-visite are
shown frozen (no Ken Burns zoom) - _FRZ.
"""

_C = "https://upload.wikimedia.org/wikipedia/commons"
_A = "/assets/images/chancery"
_N = "/assets/images/nativity-church"

IMAGES = {
    "CHURCHNIGHT": f"{_C}/f/f5/Church_of_the_Nativity_of_the_Blessed_Virgin_Mary%2C_night%2C_July_2017.jpg",
    "CHURCHINT": f"{_C}/1/1f/Church_of_the_Nativity_of_the_Blessed_Virgin_Mary_5%2C_Nov_06.JPG",
    "PUNGGOLPARK": f"{_C}/3/3e/Punggol_Park%2C_Nov_06.JPG",
    "HOUGANGHDB": f"{_C}/4/4b/Hougang_HDB_3.JPG",
    "WPHOUGANG": f"{_C}/9/9c/WorkersPartyHougangSupporters.jpg",
    "MAISTRE": f"{_C}/c/c0/Ambroise_Maistre%2C_MEP_missionary_%281821-1866%29.jpg",
    "MARIANSTATUE": f"{_A}/nativity-old-marian-statue.jpg",
    "AERIAL": f"{_A}/nativity-aerial.jpg",
    "HIESFACADE": f"{_A}/hies-facade-1910s.jpg",
    "HIESGROUP": f"{_A}/hies-anniversary.jpg",
    "KAMPONGHOUSES": f"{_A}/aukang-kampong-houses.jpg",
    "PARISHIONERS": f"{_A}/aukang-parishioners.jpg",
    "FISHERMAN": f"{_A}/aukang-fisherman.jpg",
    "PUNGGOLGIRLS": f"{_A}/aukang-punggol-girls.jpg",
    "CHNGFAMILY": f"{_A}/aukang-chng-family-1932.jpg",
    "NAVE": f"{_N}/nativity-nave.jpg",
    "FRONTSTATUE": f"{_N}/nativity-front-statue.jpg",
    "STATUELOW": f"{_N}/nativity-statue-tower.jpg",
    "AISLE": f"{_N}/nativity-aisle-altar.jpg",
    "BOARD": f"{_N}/nativity-heritage-trail-board.jpg",
}

CREDITS = {}  # credits resolve from the post/gallery captions

THUMBNAIL = [
    {"img": "AERIAL", "pan": (0.5, 0.5)},
    {"img": "FRONTSTATUE", "pan": (0.5, 1.0)},
    {"img": "NAVE", "pan": (0.5, 0.95)},
    {"img": "CHURCHNIGHT", "pan": (0.5, 0.5)},
]

_CVZ = {"type": "cover", "zoom": [1.0, 1.08, 1.14], "pan": [(0.5, 0.5)] * 3, "ease": "ease-in-out"}
_CVL = {"type": "cover", "zoom": [1.06, 1.06, 1.06], "pan": [(0.2, 0.5), (0.5, 0.5), (0.8, 0.5)], "ease": "ease-in-out"}
_LBI = {"type": "letterbox", "zoom": [1.0, 1.04, 1.08], "pan": [(0.5, 0.5)] * 3, "ease": "ease-in-out"}
_LBW = {"type": "letterbox", "zoom": [1.0, 1.05, 1.10], "pan": [(0.5, 0.5)] * 3, "ease": "ease-in-out"}
_LBO = {"type": "letterbox", "zoom": [1.08, 1.04, 1.0], "pan": [(0.5, 0.5)] * 3, "ease": "ease-out"}
_FRZ = {"type": "letterbox", "zoom": [1.0, 1.0, 1.0], "pan": [(0.5, 0.5)] * 3, "ease": "linear"}
_NAV = {"type": "cover", "zoom": [1.0, 1.08, 1.14], "pan": [(0.5, 0.95)] * 3, "ease": "ease-in-out"}
_FRO = {"type": "cover", "zoom": [1.0, 1.08, 1.14], "pan": [(0.5, 1.0)] * 3, "ease": "ease-in-out"}
_STA = {"type": "cover", "zoom": [1.0, 1.08, 1.14], "pan": [(0.5, 0.8)] * 3, "ease": "ease-in-out"}
_AIS = {"type": "cover", "zoom": [1.0, 1.08, 1.14], "pan": [(0.5, 0.95)] * 3, "ease": "ease-in-out"}

SLIDES = [
    {"img": "AERIAL", "title": "The lane was named after my school", **_LBI},   # 0  s0-4
    {"type": "route-walk"},                                                    # 1  s5-8  MANUAL - route clip spliced over
    {"img": "MARIANSTATUE", "title": "Sunday walk to Mass", **_LBI},           # 2  s9-11
    {"img": "MAISTRE", "title": "Fr Maistre buys the land, 1857", **_FRZ},     # 3  s12-13
    {"img": "CHURCHNIGHT", "title": "A Neo-Gothic church, blessed 1901", **_CVZ},  # 4  s14-15
    {"img": "NAVE", "title": "Mass in Teochew, school next door", **_NAV},     # 5  s16-17
    {"img": "HIESFACADE", "title": "Holy Innocents' English School, 1916", **_LBI},  # 6  s18-20
    {"img": "HIESGROUP", "title": "A tangle of Holy Innocents schools", **_LBW},     # 7  s21-22
    {"img": "HIESFACADE", "title": "Renamed Montfort, 1958", **_LBO},          # 8  s23-25
    {"img": "KAMPONGHOUSES", "title": "Montfort leaves; the lane is cleared", **_LBI},  # 9  s26-29
    {"img": "FISHERMAN", "title": "Teochew planters and the kangchu", **_FRZ}, # 10 s30
    {"img": "PARISHIONERS", "title": "Twenty kangkars by 1849", **_LBW},       # 11 s31
    {"img": "CHNGFAMILY", "title": "Nine in ten still Teochew, 1986", **_FRZ}, # 12 s32
    {"img": "PUNGGOLPARK", "title": "Kangkar cleared, 1984", **_CVL},          # 13 s33-34
    {"img": "PUNGGOLGIRLS", "title": "Punggol End and Wak Sumang", **_FRZ},    # 14 s35-37
    {"img": "KAMPONGHOUSES", "title": "The port lasted until 1997", **_LBO},   # 15 s38-39
    {"img": "HOUGANGHDB", "title": "Hougang New Town rises", **_CVZ},          # 16 s40-41
    {"img": "AERIAL", "title": "One thing never got redeveloped", **_CVZ},     # 17 s42-43
    {"img": "WPHOUGANG", "title": "Workers' Party since 1991", **_CVL},        # 18 s44
    {"img": "FRONTSTATUE", "title": "What's left is the walk", **_FRO},        # 19 s45-46
    {"img": "AISLE", "title": "The church that outlasted it all", **_AIS},     # 20 s47
    {"img": "STATUELOW", "title": "The rare fixed points", **_STA},            # 21 s48-49
    {"img": "BOARD", "title": "Still able to find my way back", **_LBI},       # 22 s50
]

SCHEDULE = [(0.0, 0), (28.475, 1), (55.675, 2), (77.425, 3), (91.75, 4), (108.4, 5), (127.425, 6), (149.025, 7), (165.625, 8), (191.275, 9), (212.675, 10), (222.875, 11), (229.7, 12), (239.2, 13), (253.15, 14), (279.55, 15), (298.3, 16), (318.25, 17), (332.875, 18), (346.475, 19), (360.475, 20), (372.8, 21), (393.175, 22)]
TOTAL_DURATION = 399.0
TIMING_JSON = "audio/jalan-payoh-lai-kangkar-montfort-nativity-church.timing.json"

AVATAR = {"ranges": [(0, 30), (-30, None)], "motion": True}
