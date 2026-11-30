"""Video config for the Old Parliament House post.

The pool is the post and gallery's twenty pictures:
the Arts House today (facade, wide, portrait, blue
hour, 2006), Thomson's 1846 painting of the Public
Offices, Empress Place c. 1910 and in 1965, the
bronze elephant (2023 and 2010), the preserved
chamber (2015 and 2011), the Victoria Theatre (1960
and 1973-74), the Asian Civilisations Museum, a
Civic District aerial, Coleman's Armenian Church
and Caldwell House, and the new Parliament House
from two angles.

Named-place audit: the ACM photograph runs only
under s31-32, whose sentence names the museum's
oldest section as the courthouse the court left
for. The new Parliament House photographs run only
under s72-75, the walk-next-door sentences. The
Victoria Theatre 1973-74 view runs under s43, the
sentence that names the Town Hall site the theatre
now occupies; the 1960 view under s50, where the
post itself places it, in the Assembly years. The
Armenian Church and Caldwell House - Coleman's
other survivors, named in no sentence - run under
the Coleman sentences s9 and s36-37, titled as his.
The chamber photographs carry the Assembly,
Parliament and chamber-on-tape sections (s47-71),
alternating the 2015 and 2011 views. The PORTRAIT
view, taken from Old Parliament Lane, runs under
s75, the street-renaming sentence.

58 slides, 884.75s. Longest dwell 23.93s
(slide 57, the 2020 COVID sitting sentence); no
slide reaches 30s. Narration: Kokoro with the
OpenVoice clone. Pronunciation: 7 overrides filed
2026-11-29 (5 at draft, Jeyaretnam and Jeyaretnam's
with the tape section), NOT ear-verified yet.
AVATAR: first and last 30s, cartoon with motion.
"""


IMAGES = {
    "HERO": "https://upload.wikimedia.org/wikipedia/commons/d/d4/The_Arts_House%2C_Singapore_%282023%29-L1003662.jpg",
    "THOMSON": "https://upload.wikimedia.org/wikipedia/commons/d/df/Public_Offices%2C_Singapore_by_John_Turnbull_Thomson_1846.jpg",
    "EMPRESS10": "https://upload.wikimedia.org/wikipedia/commons/thumb/a/a8/KITLV_-_79896_-_Kleingrothe%2C_C.J._-_Medan_-_Empress_Place_in_Singapore_-_circa_1910.tif/lossy-page1-1920px-KITLV_-_79896_-_Kleingrothe%2C_C.J._-_Medan_-_Empress_Place_in_Singapore_-_circa_1910.tif.jpg",
    "ELEPHANT": "https://upload.wikimedia.org/wikipedia/commons/5/55/At_Singapore_2023_083_-_Elephant_statue_at_the_Old_Parliament_House%2C_Singapore.jpg",
    "VICTORIA60": "https://upload.wikimedia.org/wikipedia/commons/3/3d/Victoria_Theatre_Singapore_May_1960.jpg",
    "CHAMBER": "https://upload.wikimedia.org/wikipedia/commons/7/79/Former_Parliamentary_Chamber%2C_The_Arts_House_at_the_Old_Parliament%2C_Singapore_-_20151021.jpg",
    "NEWPARL": "https://upload.wikimedia.org/wikipedia/commons/f/f0/Singapore_Parliament-House-01.jpg",
    "BLUEHOUR": "https://upload.wikimedia.org/wikipedia/commons/5/5f/The_Arts_House_during_blue_hour_%282023%29-L1003783.jpg",
    "WIDE": "https://upload.wikimedia.org/wikipedia/commons/8/89/Antiguo_parlamento%2C_Singapur%2C_2023-08-17%2C_DD_82-84_HDR.jpg",
    "PORTRAIT": "https://upload.wikimedia.org/wikipedia/commons/f/f5/Arts_House_Singapore.jpg",
    "FEB06": "https://upload.wikimedia.org/wikipedia/commons/7/7c/Old_Parliament_House%2C_Singapore%2C_Feb_06.JPG",
    "CHAMBER11": "https://upload.wikimedia.org/wikipedia/commons/b/b2/Former_Parliamentary_Chamber%2C_The_Arts_House_at_the_Old_Parliament%2C_Singapore_-_20110407-01.JPG",
    "ELEPHANT10": "https://upload.wikimedia.org/wikipedia/commons/6/65/Elephant_statue_at_the_Old_Parliament_House%2C_Singapore_-_20100815.jpg",
    "EMPRESS65": "https://upload.wikimedia.org/wikipedia/commons/2/29/EmpressPlaceBuilding-DalhousieObelisk-Singapore-1965.jpg",
    "VICTORIA74": "https://upload.wikimedia.org/wikipedia/commons/7/78/Singapore-Victoria_Theatre_and_Concert_Hall-1973-74-WUS08256.jpg",
    "ACM": "https://upload.wikimedia.org/wikipedia/commons/b/bf/Asian_Civilisations_Museum%2C_Singapore.jpg",
    "AERIAL": "https://upload.wikimedia.org/wikipedia/commons/d/d4/Aerial_view_of_the_Civic_District%2C_Singapore_-_20110224.jpg",
    "ARMENIAN": "https://upload.wikimedia.org/wikipedia/commons/3/36/Singapore_Armenian-Church-01.jpg",
    "CALDWELL": "https://upload.wikimedia.org/wikipedia/commons/e/eb/A_front_view_of_the_Former_Convent_of_the_Holy_Infant_Jesus_Chapel_and_Caldwell_House_%28now_CHIJMES%29.jpg",
    "NEWPARL2": "https://upload.wikimedia.org/wikipedia/commons/7/79/Singapore_Parliament-House-02.jpg",
}

# Every image is captioned in the post or its gallery.
CREDITS = {}

# The channel's 2x2 thumbnail grid, in story order: the
# house today, the 1846 courthouse, the elephant, the chamber.
THUMBNAIL = [
    {"img": "HERO", "pan": (0.5, 0.5)},
    {"img": "THOMSON", "pan": (0.5, 0.5)},
    {"img": "ELEPHANT", "pan": (0.5, 0.5)},
    {"img": "CHAMBER", "pan": (0.5, 0.5)},
]

_E = "ease-in-out"

SLIDES = [
    {"img": "HERO", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Old Parliament House today"},  # 0  (s0-1) (17.85s)
    {"img": "WIDE", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Arts House, wide view, 2023"},  # 1  (s2-3) (18.55s)
    {"img": "BLUEHOUR", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Arts House at blue hour"},  # 2  (s4-5) (15.18s)
    {"img": "AERIAL", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Aerial view of the Civic District, 2011"},  # 3  (s6-7) (13.80s)
    {"img": "PORTRAIT", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Arts House, portrait view"},  # 4  (s8) (13.22s)
    {"img": "ARMENIAN", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Armenian Church, by Coleman"},  # 5  (s9) (17.43s)
    {"img": "WIDE", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Arts House, wide view, 2023"},  # 6  (s10) (10.90s)
    {"img": "THOMSON", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The building as the Public Offices in 1846"},  # 7  (s11-13) (19.45s)
    {"img": "EMPRESS10", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Empress Place about 1910"},  # 8  (s14-15) (18.25s)
    {"img": "HERO", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Old Parliament House today"},  # 9  (s16-17) (11.78s)
    {"img": "THOMSON", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The building as the Public Offices in 1846"},  # 10  (s18-20) (21.73s)
    {"img": "EMPRESS10", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Empress Place about 1910"},  # 11  (s21) (18.40s)
    {"img": "THOMSON", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The building as the Public Offices in 1846"},  # 12  (s22-23) (14.00s)
    {"img": "EMPRESS10", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Empress Place about 1910"},  # 13  (s24-25) (10.85s)
    {"img": "THOMSON", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The building as the Public Offices in 1846"},  # 14  (s26) (17.43s)
    {"img": "EMPRESS10", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Empress Place about 1910"},  # 15  (s27-28) (22.55s)
    {"img": "THOMSON", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The building as the Public Offices in 1846"},  # 16  (s29-30) (15.15s)
    {"img": "ACM", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Asian Civilisations Museum"},  # 17  (s31-32) (19.15s)
    {"img": "EMPRESS10", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Empress Place about 1910"},  # 18  (s33-34) (21.05s)
    {"img": "WIDE", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Arts House, wide view, 2023"},  # 19  (s35) (18.05s)
    {"img": "CALDWELL", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Caldwell House, by Coleman"},  # 20  (s36-37) (22.90s)
    {"img": "EMPRESS10", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Empress Place about 1910"},  # 21  (s38-39) (16.02s)
    {"img": "HERO", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Old Parliament House today"},  # 22  (s40) (11.53s)
    {"img": "ELEPHANT", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The bronze elephant"},  # 23  (s41) (12.85s)
    {"img": "ELEPHANT10", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The elephant statue, 2010"},  # 24  (s42) (12.70s)
    {"img": "VICTORIA74", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Victoria Theatre and Concert Hall, 1973-74"},  # 25  (s43) (16.95s)
    {"img": "ELEPHANT", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The bronze elephant"},  # 26  (s44) (6.03s)
    {"img": "ELEPHANT10", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The elephant statue, 2010"},  # 27  (s45) (19.80s)
    {"img": "HERO", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Old Parliament House today"},  # 28  (s46) (5.78s)
    {"img": "CHAMBER11", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The former Parliamentary Chamber, 2011"},  # 29  (s47) (9.47s)
    {"img": "CHAMBER", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The old chamber"},  # 30  (s48) (16.65s)
    {"img": "CHAMBER11", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The former Parliamentary Chamber, 2011"},  # 31  (s49) (12.43s)
    {"img": "VICTORIA60", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Victoria Theatre in May 1960"},  # 32  (s50) (17.57s)
    {"img": "CHAMBER", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The old chamber"},  # 33  (s51-52) (15.50s)
    {"img": "CHAMBER11", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The former Parliamentary Chamber, 2011"},  # 34  (s53) (12.35s)
    {"img": "EMPRESS65", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Empress Place Building and the Dalhousie Obelisk, 1965"},  # 35  (s54) (9.15s)
    {"img": "CHAMBER", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The old chamber"},  # 36  (s55-56) (16.23s)
    {"img": "EMPRESS65", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Empress Place Building and the Dalhousie Obelisk, 1965"},  # 37  (s57) (18.23s)
    {"img": "CHAMBER11", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The former Parliamentary Chamber, 2011"},  # 38  (s58) (19.35s)
    {"img": "CHAMBER", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The old chamber"},  # 39  (s59-60) (19.38s)
    {"img": "CHAMBER11", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The former Parliamentary Chamber, 2011"},  # 40  (s61) (15.45s)
    {"img": "CHAMBER", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The old chamber"},  # 41  (s62-63) (12.50s)
    {"img": "CHAMBER11", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The former Parliamentary Chamber, 2011"},  # 42  (s64) (10.88s)
    {"img": "CHAMBER", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The old chamber"},  # 43  (s65) (15.30s)
    {"img": "CHAMBER11", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The former Parliamentary Chamber, 2011"},  # 44  (s66) (15.50s)
    {"img": "CHAMBER", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The old chamber"},  # 45  (s67) (13.60s)
    {"img": "CHAMBER11", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The former Parliamentary Chamber, 2011"},  # 46  (s68-69) (13.80s)
    {"img": "CHAMBER", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The old chamber"},  # 47  (s70-71) (11.32s)
    {"img": "NEWPARL2", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Parliament House from another angle"},  # 48  (s72) (6.85s)
    {"img": "NEWPARL", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The new Parliament House"},  # 49  (s73) (21.25s)
    {"img": "NEWPARL2", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Parliament House from another angle"},  # 50  (s74) (11.53s)
    {"img": "PORTRAIT", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Arts House, portrait view"},  # 51  (s75) (8.60s)
    {"img": "FEB06", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Old Parliament House in February 2006"},  # 52  (s76) (14.07s)
    {"img": "BLUEHOUR", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Arts House at blue hour"},  # 53  (s77) (16.32s)
    {"img": "CHAMBER", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The old chamber"},  # 54  (s78) (13.45s)
    {"img": "CHAMBER11", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The former Parliamentary Chamber, 2011"},  # 55  (s79) (17.77s)
    {"img": "BLUEHOUR", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Arts House at blue hour"},  # 56  (s80) (23.93s)
    {"img": "ELEPHANT", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The bronze elephant"},  # 57  (s81-82) (17.02s)
]

SCHEDULE = [
    (0.000, 0), (17.850, 1), (36.400, 2),
    (51.575, 3), (65.375, 4), (78.600, 5),
    (96.025, 6), (106.925, 7), (126.375, 8),
    (144.625, 9), (156.400, 10), (178.125, 11),
    (196.525, 12), (210.525, 13), (221.375, 14),
    (238.800, 15), (261.350, 16), (276.500, 17),
    (295.650, 18), (316.700, 19), (334.750, 20),
    (357.650, 21), (373.675, 22), (385.200, 23),
    (398.050, 24), (410.750, 25), (427.700, 26),
    (433.725, 27), (453.525, 28), (459.300, 29),
    (468.775, 30), (485.425, 31), (497.850, 32),
    (515.425, 33), (530.925, 34), (543.275, 35),
    (552.425, 36), (568.650, 37), (586.875, 38),
    (606.225, 39), (625.600, 40), (641.050, 41),
    (653.550, 42), (664.425, 43), (679.725, 44),
    (695.225, 45), (708.825, 46), (722.625, 47),
    (733.950, 48), (740.800, 49), (762.050, 50),
    (773.575, 51), (782.175, 52), (796.250, 53),
    (812.575, 54), (826.025, 55), (843.800, 56),
    (867.725, 57),
]
TOTAL_DURATION = 884.750
TIMING_JSON = "audio/the-old-parliament-house-the-1827-house-that-was-a-courthouse-an-assembly-and-a-parliament.timing.json"

AVATAR = {"ranges": [(0, 30), (-30, None)], "motion": True}
