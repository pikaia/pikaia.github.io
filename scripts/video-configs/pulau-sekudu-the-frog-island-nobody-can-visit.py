"""Video config for the Pulau Sekudu post.

The pool is the post and gallery's nineteen pictures:
the islet itself in 2007 and 2008 (panorama, portrait,
the distant strip), its boulders from the boardwalk
(2015), the 1945 map of Ubin, and the Chek Jawa
vantage that is the only way the island is seen -
House No. 1, the boardwalk, the Jejawi Tower and its
view, the low-tide flats and seagrass, the forest
today and the shore at evening.

Named-place audit: Sekudu's own frames carry the
island's beats. GRANITE15 is an unnamed Chek Jawa
shore boulder, captioned as such in the post; it runs
only under granite-generality sentences (the
companion rocks, the island's geology, the no-jetty
record), never presented as Sekudu or as Batu Kodok.
The 1945 map, the panorama and the distant strip are
letterboxed so nothing is cropped away. No
photograph taken on the island exists in the cleared
pool; every frame is the view from across the water,
which is the post's subject.

52 slides, 720.63s. Longest dwell 20.82s (slide 13,
the children's retelling, a single sentence); no
slide reaches 30s. Narration: Kokoro with the
OpenVoice clone. Pronunciation: 7 overrides filed
2026-11-30, NOT ear-verified yet; "Babi" unflagged
and still to pass Chris's ear. AVATAR: first and
last 30s, cartoon with motion.
"""


IMAGES = {
    "PANO07": "https://upload.wikimedia.org/wikipedia/commons/4/4c/Pulau_Sekudu%2C_Aug_07.jpg",
    "ISLET08": "https://upload.wikimedia.org/wikipedia/commons/0/05/Pulau_Sekudu_08Jul.jpg",
    "BOULDERS15": "https://upload.wikimedia.org/wikipedia/commons/0/0f/Singapore_Pulau_Ubin_Chek_Jawa_20.jpg",
    "JETTY15": "https://upload.wikimedia.org/wikipedia/commons/f/f2/Singapore_Pulau_Ubin_Chek_Jawa_10.jpg",
    "MAP1945": "https://upload.wikimedia.org/wikipedia/commons/d/dc/P_Ubin_1945_map.jpg",
    "GRANITE15": "https://upload.wikimedia.org/wikipedia/commons/6/6d/Singapore_Pulau_Ubin_Chek_Jawa_06.jpg",
    "BOARDWALK15": "https://upload.wikimedia.org/wikipedia/commons/5/51/Coastal_boardwalk_at_Chek_Jawa_-_panoramio_%281%29.jpg",
    "SEA15": "https://upload.wikimedia.org/wikipedia/commons/1/11/Coastal_boardwalk_at_Chek_Jawa_-_panoramio.jpg",
    "SHORE07": "https://upload.wikimedia.org/wikipedia/commons/b/b5/Chek_Jawa_33%2C_Aug_07.JPG",
    "MUDFLAT07": "https://upload.wikimedia.org/wikipedia/commons/1/12/Chek_Jawa_14%2C_Aug_07.JPG",
    "SEAGRASS15": "https://upload.wikimedia.org/wikipedia/commons/b/b2/Singapore_Pulau_Ubin_Chek_Jawa_50.jpg",
    "GOLDEN09": "https://upload.wikimedia.org/wikipedia/commons/a/a8/Chek_Jawa%2C_Singapore_%283940295137%29.jpg",
    "HOUSEBW": "https://upload.wikimedia.org/wikipedia/commons/d/d5/Singapore_Pulau_Ubin_Chek_Jawa_24.jpg",
    "HOUSETREE": "https://upload.wikimedia.org/wikipedia/commons/8/85/Singapore_Pulau_Ubin_Chek_Jawa_23.jpg",
    "HOUSEGDN": "https://upload.wikimedia.org/wikipedia/commons/0/01/Chek_Jawa_Visitor_Centre%2C_Pulau_Ubin_%E2%80%93_Singapore_%283817430741%29.jpg",
    "TOWER07": "https://upload.wikimedia.org/wikipedia/commons/8/82/Chek_Jawa_4%2C_Aug_07.JPG",
    "TOWERVIEW15": "https://upload.wikimedia.org/wikipedia/commons/d/d1/Singapore_Pulau_Ubin_Chek_Jawa_77.jpg",
    "FOREST23": "https://upload.wikimedia.org/wikipedia/commons/1/1d/Chek_Jawa_landscape.jpg",
    "DISTANT07": "https://upload.wikimedia.org/wikipedia/commons/f/ff/Pulau_Sekudu_2%2C_Aug_07.jpg"
}

# Every image is captioned in the post or its gallery.
CREDITS = {}

# The channel's 2x2 thumbnail grid, in story order: the
# island today, the 1945 map, the frog rock, evening.
THUMBNAIL = [
    {"img": "PANO07", "pan": (0.5, 0.5)},
    {"img": "MAP1945", "pan": (0.5, 0.5)},
    {"img": "BOULDERS15", "pan": (0.5, 0.5)},
    {"img": "GOLDEN09", "pan": (0.5, 0.5)},
]

_E = "ease-in-out"

SLIDES = [
    {"img": "PANO07", **{"type": "letterbox", "zoom": [1.0, 1.03, 1.06], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]], "ease": "linear"}, "title": "The island across the water"},  # 0  (s0-1) (9.62s)
    {"img": "ISLET08", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Opposite the visitor centre"},  # 1  (s2) (12.18s)
    {"img": "JETTY15", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The frog island"},  # 2  (s3-4) (17.30s)
    {"img": "SEA15", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Off Ubin's eastern tip"},  # 3  (s5-6) (13.50s)
    {"img": "HOUSEBW", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "House No. 1, the watching post"},  # 4  (s7) (15.97s)
    {"img": "BOARDWALK15", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "In frame from the boardwalk"},  # 5  (s8-9) (12.62s)
    {"img": "MUDFLAT07", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "One of six habitats"},  # 6  (s10-11) (12.88s)
    {"img": "DISTANT07", **{"type": "letterbox", "zoom": [1.0, 1.03, 1.06], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]], "ease": "linear"}, "title": "Tiny at high tide"},  # 7  (s12-13) (12.25s)
    {"img": "SHORE07", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "It grows at low tide"},  # 8  (s14-15) (10.07s)
    {"img": "MAP1945", **{"type": "letterbox", "zoom": [1.0, 1.03, 1.06], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]], "ease": "linear"}, "title": "The race to Johor"},  # 9  (s16-17) (16.80s)
    {"img": "ISLET08", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The forfeit: turn to stone"},  # 10  (s18-19) (11.93s)
    {"img": "BOULDERS15", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The frog stops first"},  # 11  (s20-21) (12.30s)
    {"img": "MAP1945", **{"type": "letterbox", "zoom": [1.0, 1.03, 1.06], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]], "ease": "linear"}, "title": "The stakes, two ways"},  # 12  (s22-23) (11.70s)
    {"img": "HOUSEGDN", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The children's version"},  # 13  (s24) (20.82s)
    {"img": "SEA15", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The traveller's ending"},  # 14  (s25) (15.20s)
    {"img": "HOUSETREE", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "A legend, told as one"},  # 15  (s26-27) (17.85s)
    {"img": "BOULDERS15", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "A translation that drifted"},  # 16  (s28-29) (13.88s)
    {"img": "ISLET08", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Katak, or kodok"},  # 17  (s30-31) (11.53s)
    {"img": "MAP1945", **{"type": "letterbox", "zoom": [1.0, 1.03, 1.06], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]], "ease": "linear"}, "title": "Pulau Sekodok, One Toad Island"},  # 18  (s32) (12.90s)
    {"img": "GRANITE15", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Elephant's Rock, Pig's Rock"},  # 19  (s33) (11.55s)
    {"img": "BOULDERS15", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Three animals in the sea"},  # 20  (s34) (11.97s)
    {"img": "ISLET08", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "There really is a frog"},  # 21  (s35-36) (10.95s)
    {"img": "JETTY15", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Eyes and a mouth, drawn on"},  # 22  (s37-38) (15.68s)
    {"img": "PANO07", **{"type": "letterbox", "zoom": [1.0, 1.03, 1.06], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]], "ease": "linear"}, "title": "Still a frog, say the surveys"},  # 23  (s39) (15.90s)
    {"img": "GRANITE15", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "A rock of granite"},  # 24  (s40-41) (15.72s)
    {"img": "BOARDWALK15", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Rounded boulders, coral rubble"},  # 25  (s42-43) (19.55s)
    {"img": "MUDFLAT07", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The second face, at low tide"},  # 26  (s44-45) (16.88s)
    {"img": "SEAGRASS15", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Seagrass and small life"},  # 27  (s46) (13.80s)
    {"img": "DISTANT07", **{"type": "letterbox", "zoom": [1.0, 1.03, 1.06], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]], "ease": "linear"}, "title": "Under water again"},  # 28  (s47-48) (13.43s)
    {"img": "SHORE07", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Counted in 2001"},  # 29  (s49) (17.88s)
    {"img": "HOUSEGDN", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Inside the reprieve"},  # 30  (s50-51) (17.35s)
    {"img": "HOUSEBW", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Deferred; opened in 2007"},  # 31  (s52) (16.52s)
    {"img": "BOARDWALK15", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The closed island"},  # 32  (s53-54) (10.20s)
    {"img": "MUDFLAT07", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The deep channel"},  # 33  (s55-56) (16.50s)
    {"img": "JETTY15", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Off limits since 2007"},  # 34  (s57-58) (8.90s)
    {"img": "SEA15", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Research permits only"},  # 35  (s59) (13.03s)
    {"img": "SEAGRASS15", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The walks stay on Chek Jawa"},  # 36  (s60-61) (9.72s)
    {"img": "ISLET08", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The survey teams land"},  # 37  (s62) (16.55s)
    {"img": "GRANITE15", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "No kampong, no jetty"},  # 38  (s63) (12.30s)
    {"img": "BOULDERS15", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Nets and traps, left behind"},  # 39  (s64) (17.05s)
    {"img": "DISTANT07", **{"type": "letterbox", "zoom": [1.0, 1.03, 1.06], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]], "ease": "linear"}, "title": "What lives on it"},  # 40  (s65-66) (8.90s)
    {"img": "SHORE07", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The survey logbook"},  # 41  (s67) (9.75s)
    {"img": "SEAGRASS15", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Knobbly sea stars"},  # 42  (s68) (10.97s)
    {"img": "MUDFLAT07", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Dugong feeding trails"},  # 43  (s69) (14.88s)
    {"img": "BOARDWALK15", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Sponge gardens, and bad years"},  # 44  (s70-71) (18.98s)
    {"img": "GOLDEN09", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Largely unscathed in 2024"},  # 45  (s72-74) (17.55s)
    {"img": "JETTY15", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "No oil off Chek Jawa"},  # 46  (s75) (14.43s)
    {"img": "PANO07", **{"type": "letterbox", "zoom": [1.0, 1.03, 1.06], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]], "ease": "linear"}, "title": "A view, in the end"},  # 47  (s76-77) (10.97s)
    {"img": "TOWERVIEW15", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "From window, jetty and tower"},  # 48  (s78) (16.77s)
    {"img": "FOREST23", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "No size, no jetty, no village"},  # 49  (s79) (9.10s)
    {"img": "HOUSETREE", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "A rock somebody gave eyes"},  # 50  (s80) (12.25s)
    {"img": "GOLDEN09", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The frog that lost the race"},  # 51  (s81) (13.35s)
]

SCHEDULE = [
    (0.000, 0), (9.625, 1), (21.800, 2),
    (39.100, 3), (52.600, 4), (68.575, 5),
    (81.200, 6), (94.075, 7), (106.325, 8),
    (116.400, 9), (133.200, 10), (145.125, 11),
    (157.425, 12), (169.125, 13), (189.950, 14),
    (205.150, 15), (223.000, 16), (236.875, 17),
    (248.400, 18), (261.300, 19), (272.850, 20),
    (284.825, 21), (295.775, 22), (311.450, 23),
    (327.350, 24), (343.075, 25), (362.625, 26),
    (379.500, 27), (393.300, 28), (406.725, 29),
    (424.600, 30), (441.950, 31), (458.475, 32),
    (468.675, 33), (485.175, 34), (494.075, 35),
    (507.100, 36), (516.825, 37), (533.375, 38),
    (545.675, 39), (562.725, 40), (571.625, 41),
    (581.375, 42), (592.350, 43), (607.225, 44),
    (626.200, 45), (643.750, 46), (658.175, 47),
    (669.150, 48), (685.925, 49), (695.025, 50),
    (707.275, 51),
]
TOTAL_DURATION = 720.625
TIMING_JSON = "audio/pulau-sekudu-the-frog-island-nobody-can-visit.timing.json"

AVATAR = {"ranges": [(0, 30), (-30, None)], "motion": True}
