"""Video config for the Three Worlds post.

The pool is the post and gallery's seventeen pictures:
the one public-domain period photograph of each park
(New World 1949, Great World c. 1950, Happy World
1940s), the reconstructed New World gate, the two malls
on the New World and Great World sites, the Great World
MRT exit, the Gay World plot and hotel, the parks'
streets (Jalan Besar, River Valley Road, Geylang Road
by day and night), the Sungei Road market, the old
Kallang Airport terminal, the National Stadium and a
Kallang aerial.

Named-place audit: each park's period photograph runs
under its own park's sentences. Jalan Besar (named at
s2, s16, s21) runs under s6, s13, s17 and s21 - the
street New World fronted, and s21 is the neon arch that
faced it. River Valley Road (named at s36) runs under
s36 and s38. Geylang Road's shophouses run under s50
and the Geylang school sentences s56-57; Geylang Road
by night under the nightlife sentences s5, s54 and
s71-72 - it names no other place. The National Stadium
photograph runs only under s83, the stadium-district
sentence; the old Kallang Airport terminal under
s81-82, which name the airport. The MRT exit runs
under s47 and s79, which name the station. No graphic
slides, so nothing is letterboxed in this config.

67 slides, 1,092.38s. Longest dwell 28.70s (slide 2,
the Free Press quotation); no slide reaches 30s.
Narration: Kokoro with the OpenVoice clone.
Pronunciation: 23 overrides filed 2026-11-28/29, NOT
ear-verified yet. AVATAR: first and last 30s, cartoon
with motion.
"""


IMAGES = {
    "NW49": "https://upload.wikimedia.org/wikipedia/commons/0/0b/New_World_Amusement_Park.jpg",
    "NWGATE": "https://upload.wikimedia.org/wikipedia/commons/7/7e/New_World_Gateway_-Singapore%2C_2010.jpg",
    "JALAN": "https://upload.wikimedia.org/wikipedia/commons/f/f8/Jalan_Besar%2C_Jan_06.JPG",
    "MALL17": "https://upload.wikimedia.org/wikipedia/commons/e/e2/City_Square_Mall_With_New_World_Gateway%2C_Singapore%2C_July_2017.jpg",
    "MALL25": "https://upload.wikimedia.org/wikipedia/commons/4/41/City_Square_Mall_at_night%2C_Singapore%2C_December_2025.jpg",
    "SUNGEI": "https://upload.wikimedia.org/wikipedia/commons/a/a4/Sungei_Road_Thieves_Market_Singapore._%288069648206%29.jpg",
    "GW50": "https://upload.wikimedia.org/wikipedia/commons/7/70/Great_World_Amusement_Park.jpg",
    "MALL06": "https://upload.wikimedia.org/wikipedia/commons/2/2b/Great_World_City_3%2C_Jul_06.JPG",
    "RIVER": "https://upload.wikimedia.org/wikipedia/commons/a/af/River_Valley_Road.JPG",
    "MRT": "https://upload.wikimedia.org/wikipedia/commons/b/b5/TE15_Great_World_MRT_Exit_1_20221221_122420.jpg",
    "HW40": "https://upload.wikimedia.org/wikipedia/commons/d/d9/Happy_World_Amusement_Park.jpg",
    "PLOT": "https://upload.wikimedia.org/wikipedia/commons/b/bc/Gay_World_Amusement_Park.jpg",
    "HOTEL": "https://upload.wikimedia.org/wikipedia/commons/d/d6/Gay_World_Hotel.jpg",
    "SHOPH": "https://upload.wikimedia.org/wikipedia/commons/1/16/Geylang_Road_Shophouses.jpg",
    "GEYNIGHT": "https://upload.wikimedia.org/wikipedia/commons/a/ae/Geylang-Road-By-Night-2008.jpg",
    "AIRPORT": "https://upload.wikimedia.org/wikipedia/commons/a/af/Former_People%27s_Association_headquarters_at_old_Kallang_Airport%2C_Singapore.jpg",
    "STADIUM": "https://upload.wikimedia.org/wikipedia/commons/8/87/National_Stadium%2C_Singapore%2C_17_May_2015.jpg",
    "KALLANG": "https://upload.wikimedia.org/wikipedia/commons/4/46/Ariel_View_of_Kallang_202411.jpg",
}

# Every image is captioned in the post or its gallery.
CREDITS = {}

# The channel's 2x2 thumbnail grid, in story order: the
# three parks in their prime, then the surviving gate.
THUMBNAIL = [
    {"img": "NW49", "pan": (0.5, 0.5)},
    {"img": "GW50", "pan": (0.5, 0.5)},
    {"img": "HW40", "pan": (0.5, 0.5)},
    {"img": "NWGATE", "pan": (0.5, 0.5)},
]

_E = "ease-in-out"

SLIDES = [
    {"img": "NW49", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "New World Amusement Park, 1949"},  # 0  (s0-1) (9.32s)
    {"img": "KALLANG", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Kallang from the air, 2024"},  # 1  (s2) (20.70s)
    {"img": "NW49", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "A reporter's promise, 1937"},  # 2  (s3-4) (28.70s)
    {"img": "GEYNIGHT", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Geylang Road by night"},  # 3  (s5) (10.30s)
    {"img": "JALAN", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Jalan Besar today"},  # 4  (s6) (10.08s)
    {"img": "NW49", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The spark: the 1922 exhibition"},  # 5  (s7) (20.40s)
    {"img": "GW50", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Great World Amusement Park, c. 1950"},  # 6  (s8-9) (20.88s)
    {"img": "NW49", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The fashionable name"},  # 7  (s10-11) (13.95s)
    {"img": "SUNGEI", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Sungei Road market, 2012"},  # 8  (s12) (17.65s)
    {"img": "JALAN", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Ten to twenty cents at the gate"},  # 9  (s13) (12.55s)
    {"img": "NW49", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Fifty thousand on a festive night"},  # 10  (s14) (21.88s)
    {"img": "NW49", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "New World opens, 1923"},  # 11  (s15-16) (22.12s)
    {"img": "JALAN", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Boxing within three months"},  # 12  (s17) (16.18s)
    {"img": "NW49", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Shaw takes full control"},  # 13  (s18) (8.93s)
    {"img": "NW49", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The first public cabaret, 1929"},  # 14  (s19-20) (16.43s)
    {"img": "JALAN", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "First talkie; the neon arch, 1932"},  # 15  (s21) (13.35s)
    {"img": "NW49", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The air-conditioned cabaret, 1938"},  # 16  (s22) (22.23s)
    {"img": "NW49", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Five stages of opera"},  # 17  (s23) (14.95s)
    {"img": "JALAN", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Joget at Bunga Tanjong"},  # 18  (s24) (11.43s)
    {"img": "NW49", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Where getai began"},  # 19  (s25-26) (18.80s)
    {"img": "NW49", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Terang Bulan, the singing cafe, 1953"},  # 20  (s27-28) (16.57s)
    {"img": "NW49", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "King Kong, and Rose Chan"},  # 21  (s29) (17.62s)
    {"img": "NW49", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Sakura Teng; a boxer dies, 1934"},  # 22  (s30-31) (26.17s)
    {"img": "MALL17", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "City Square Mall, 2017"},  # 23  (s32) (13.43s)
    {"img": "MALL25", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "City Square Mall at night, 2025"},  # 24  (s33-34) (12.88s)
    {"img": "NWGATE", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The New World gate at City Green"},  # 25  (s35) (11.93s)
    {"img": "RIVER", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "River Valley Road"},  # 26  (s36) (17.05s)
    {"img": "GW50", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Lee Choon Yung's park, 1931"},  # 27  (s37) (17.98s)
    {"img": "RIVER", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "A humble start: 150 wooden stalls"},  # 28  (s38) (14.23s)
    {"img": "GW50", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Shaw buys Great World, 1941"},  # 29  (s39) (8.60s)
    {"img": "GW50", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Four Shaw cinemas"},  # 30  (s40) (14.95s)
    {"img": "GW50", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Wing Choon Yuen and Diamond"},  # 31  (s41) (13.65s)
    {"img": "GW50", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Ghost Train"},  # 32  (s42) (20.90s)
    {"img": "GW50", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The grand reopening, 1958"},  # 33  (s43-44) (16.12s)
    {"img": "MALL06", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Great World City, 2006"},  # 34  (s45-46) (24.55s)
    {"img": "MRT", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Great World MRT station, 2022"},  # 35  (s47) (18.33s)
    {"img": "HW40", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Happy World Amusement Park, 1940s"},  # 36  (s48-49) (19.50s)
    {"img": "SHOPH", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Geylang Road shophouses"},  # 37  (s50) (18.52s)
    {"img": "HW40", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "A hundred new taxi dancers"},  # 38  (s51) (6.33s)
    {"img": "HW40", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The great covered stadium"},  # 39  (s52) (25.88s)
    {"img": "HW40", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Thomas Cup, 1952"},  # 40  (s53) (24.80s)
    {"img": "GEYNIGHT", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Sarong Kebaya Nights"},  # 41  (s54) (19.85s)
    {"img": "HW40", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Renamed Gay World"},  # 42  (s55) (9.35s)
    {"img": "SHOPH", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The cabaret women's school, 1946"},  # 43  (s56-57) (22.07s)
    {"img": "HW40", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Charity cabaret nights, 1953"},  # 44  (s58) (14.38s)
    {"img": "HW40", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Fire, again and again"},  # 45  (s59-60) (28.45s)
    {"img": "PLOT", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Gay World site, 2017"},  # 46  (s61-62) (12.55s)
    {"img": "PLOT", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The last tenants leave, 2000"},  # 47  (s63) (21.95s)
    {"img": "PLOT", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Demolished, 2001"},  # 48  (s64-65) (10.60s)
    {"img": "KALLANG", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Shin Segai, Dai Segai"},  # 49  (s66) (11.62s)
    {"img": "GW50", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Gambling farms; the POW camp"},  # 50  (s67) (24.15s)
    {"img": "NW49", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Blackout dances"},  # 51  (s68) (13.08s)
    {"img": "HW40", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "A technical school instead"},  # 52  (s69) (20.83s)
    {"img": "NW49", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Getai begins, quietly"},  # 53  (s70) (6.12s)
    {"img": "GEYNIGHT", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The staggered endings"},  # 54  (s71-72) (13.45s)
    {"img": "MALL25", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Television, the death blow"},  # 55  (s73) (21.25s)
    {"img": "NW49", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The anti-yellow campaign, 1959"},  # 56  (s74-75) (19.93s)
    {"img": "PLOT", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "'Ghostly and deserted', 1976"},  # 57  (s76) (18.25s)
    {"img": "MALL17", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Three kinds of afterlife"},  # 58  (s77) (5.00s)
    {"img": "NWGATE", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The gate still stands"},  # 59  (s78) (14.27s)
    {"img": "MRT", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "A name on a station"},  # 60  (s79) (17.25s)
    {"img": "HOTEL", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Gay World Hotel, 2017"},  # 61  (s80) (11.35s)
    {"img": "AIRPORT", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The old Kallang Airport terminal"},  # 62  (s81-82) (20.65s)
    {"img": "STADIUM", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The National Stadium, 2015"},  # 63  (s83) (16.05s)
    {"img": "KALLANG", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Kallang, the entertainment district"},  # 64  (s84) (8.47s)
    {"img": "NWGATE", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Three fences, three names"},  # 65  (s85) (8.15s)
    {"img": "NW49", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The bargain every mall remakes"},  # 66  (s86) (12.53s)
]

SCHEDULE = [
    (0.000, 0), (9.325, 1), (30.025, 2),
    (58.725, 3), (69.025, 4), (79.100, 5),
    (99.500, 6), (120.375, 7), (134.325, 8),
    (151.975, 9), (164.525, 10), (186.400, 11),
    (208.525, 12), (224.700, 13), (233.625, 14),
    (250.050, 15), (263.400, 16), (285.625, 17),
    (300.575, 18), (312.000, 19), (330.800, 20),
    (347.375, 21), (365.000, 22), (391.175, 23),
    (404.600, 24), (417.475, 25), (429.400, 26),
    (446.450, 27), (464.425, 28), (478.650, 29),
    (487.250, 30), (502.200, 31), (515.850, 32),
    (536.750, 33), (552.875, 34), (577.425, 35),
    (595.750, 36), (615.250, 37), (633.775, 38),
    (640.100, 39), (665.975, 40), (690.775, 41),
    (710.625, 42), (719.975, 43), (742.050, 44),
    (756.425, 45), (784.875, 46), (797.425, 47),
    (819.375, 48), (829.975, 49), (841.600, 50),
    (865.750, 51), (878.825, 52), (899.650, 53),
    (905.775, 54), (919.225, 55), (940.475, 56),
    (960.400, 57), (978.650, 58), (983.650, 59),
    (997.925, 60), (1015.175, 61), (1026.525, 62),
    (1047.175, 63), (1063.225, 64), (1071.700, 65),
    (1079.850, 66)
]
TOTAL_DURATION = 1092.375
TIMING_JSON = "audio/the-three-worlds-singapores-vanished-amusement-parks.timing.json"

AVATAR = {"ranges": [(0, 30), (-30, None)], "motion": True}
