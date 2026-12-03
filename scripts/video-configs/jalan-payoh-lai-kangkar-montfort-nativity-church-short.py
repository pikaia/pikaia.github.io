"""Shorts config for the Jalan Payoh Lai / Kangkar post.

Redo (2026-12-03): same opening excerpt (sentences 0-8, 55.675s) on the
clone-voiced narration; the closing beat now lands on Jonathan Chow's
December 2026 photographs - the church front and the statue against
the tower - where the September cut used the archive statue photo.
The lane and the cemetery are gone from the map; the church is still
there. That contrast is the Short.
"""

WIDTH, HEIGHT = 1080, 1920
BURN_CAPTIONS = True
# Made before the over-one-minute rule (2026-10-03); see validate_short_config().
SHORT_UNDER_A_MINUTE_OK = True

_A = "/assets/images/chancery"
_N = "/assets/images/nativity-church"

IMAGES = {
    "AERIAL": f"{_A}/nativity-aerial.jpg",
    "HIESFACADE": f"{_A}/hies-facade-1910s.jpg",
    "FRONTSTATUE": f"{_N}/nativity-front-statue.jpg",
    "STATUELOW": f"{_N}/nativity-statue-tower.jpg",
    "NAVE": f"{_N}/nativity-nave.jpg",
}

CREDITS = {}  # credits resolve from the post/gallery captions

THUMBNAIL = [
    {"img": "AERIAL", "pan": (0.5, 0.5)},
    {"img": "HIESFACADE", "pan": (0.5, 0.5)},
    {"img": "FRONTSTATUE", "pan": (0.5, 0.5)},
    {"img": "NAVE", "pan": (0.5, 0.5)},
]

_LB = {"type": "letterbox", "zoom": [1, 1.04, 1.08], "pan": [(0.5, 0.5)] * 3, "ease": "ease-in-out"}
_CV = {"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [(0.5, 0.5)] * 3, "ease": "ease-in-out"}
_CVS = {"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [(0.5, 0.3)] * 3, "ease": "ease-in-out"}

SLIDES = [
    {"img": "AERIAL", "title": "Born on Jalan Payoh Lai, 1960", **_LB},        # 0  s0-4
    {"img": "HIESFACADE", "title": "The shortcut: Holy Innocents' Lane", **_LB},  # 1  s5-6
    {"img": "FRONTSTATUE", "title": "Montfort was one of them", **_CV},        # 2  s7
    {"img": "STATUELOW", "title": "The lane is gone from the map", **_CVS},    # 3  s8
]

SCHEDULE = [(0.0, 0), (28.475, 1), (46.975, 2), (49.325, 3)]
TOTAL_DURATION = 55.675
TIMING_JSON = "audio/jalan-payoh-lai-kangkar-montfort-nativity-church-short.timing.json"

AVATAR = {"ranges": [(0, 20), (-20, None)], "motion": True}
