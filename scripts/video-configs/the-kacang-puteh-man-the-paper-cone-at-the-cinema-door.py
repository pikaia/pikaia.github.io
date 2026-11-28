"""Video config for the Kacang Puteh Man post.

The pool is the post and gallery's twenty pictures: The
Cathay at night and by day and in 1945, the white kabuli
chickpeas, two murukku close-ups, the 2023 school serving
(the only freely licensed photograph of kacang puteh
being served), the Roxy in 1934, the Capitol in 2008 and
restored in 2015, the Rex in 2025, the Marlborough in
1938-39, the old Queenstown Cinema, Don Christie's 1965
street-trade frames, a street vendor in 1992, the 1914
plying restaurant, Peace Centre in 2014 and before
demolition in 2024, and a popcorn stall in 2006.

Named-place audit: the Cathay sentences run on Cathay
photographs (s22-23, s25-27, s72), the Capitol sentence
(s28) on the Capitol's own photograph, and the Peace
Centre sentences (s49-62, s73-74) on Peace Centre
photographs. Where the text names a place with no freely
licensed photograph - the Hoover (s27's first half, s53),
the Odeon (s29), Tiong Bahru's King's Theatre (s30) and
Toa Payoh (s59) - the slide carries an unnamed street
frame or the place he left, never another named place's
photograph, and the slide title avoids the unpictured
name where it would mislead. The period photographs of
the sellers themselves are NAS/NLB, permission-only; a
request to NAS was sent 2026-11-28 and is pending.

50 slides, 795.95s. No slide over 30s; the longest dwell
is 27.75s. Narration: Kokoro with the OpenVoice clone.
Pronunciation: 23 overrides filed 2026-11-28; kacang and
puteh ear-verified by Chris 2026-11-28 (puteh read as
"pu tay", corrected after his ruling), the rest NOT
ear-verified yet. AVATAR: first and last 30s, cartoon
with motion.
"""

IMAGES = {
    "CATHAYNIGHT": "https://upload.wikimedia.org/wikipedia/commons/8/8c/The_Cathay-night-2009-09-02.jpg",
    "CATHAYDAY": "https://upload.wikimedia.org/wikipedia/commons/c/c2/The_Cathay-day-2009-09-02.jpg",
    "CATHAY45": "https://upload.wikimedia.org/wikipedia/commons/5/57/The_Cathay_Building_in_Singapore_1945.jpg",
    "CHANA": "https://upload.wikimedia.org/wikipedia/commons/e/e2/Kabuli_Chana.jpg",
    "MURUKKU3": "https://upload.wikimedia.org/wikipedia/commons/f/fb/Murukku-3kinds-MCB.jpg",
    "MURUKKU": "https://upload.wikimedia.org/wikipedia/commons/9/9a/Murukku.jpg",
    "LOVESG": "https://upload.wikimedia.org/wikipedia/commons/6/6d/Love_kacang_puteh.jpg",
    "ROXY": "https://upload.wikimedia.org/wikipedia/commons/d/d1/Roxy_Cinema%2C_Singapore.png",
    "CAPITOL08": "https://upload.wikimedia.org/wikipedia/commons/4/4e/CapitolTheatre.JPG",
    "CAPITOL15": "https://upload.wikimedia.org/wikipedia/commons/c/c2/Capitol_Theatre%2C_Capitol_Piazza%2C_Singapore_-_20150610-01.jpg",
    "REX25": "https://upload.wikimedia.org/wikipedia/commons/9/90/Rex_Cinema.jpg",
    "MARLBOROUGH": "https://upload.wikimedia.org/wikipedia/commons/4/42/The_Marlborough_Theatre_at_Beach_Road_around_1938_and_1939.jpg",
    "QUEENSTOWN": "https://upload.wikimedia.org/wikipedia/commons/f/fd/Former_Queenstown_Cinema.JPG",
    "BRUSH65": "https://upload.wikimedia.org/wikipedia/commons/2/2b/Brush_and_basket_street_vendor_Singapore_1965.jpg",
    "COLLYER65": "https://upload.wikimedia.org/wikipedia/commons/f/f9/Collyer_Quay_February_1965_02.jpg",
    "STREET92": "https://upload.wikimedia.org/wikipedia/commons/f/f5/Singaporestreet1992.jpg",
    "PLYING14": "https://upload.wikimedia.org/wikipedia/commons/7/71/Souvenir_of_Singapore%2C_1914_-_Plate_08_-_Plying_Restaurant.jpg",
    "PEACE14": "https://upload.wikimedia.org/wikipedia/commons/1/16/Peace_Centre%2C_Singapore.jpg",
    "PEACEOUT": "https://upload.wikimedia.org/wikipedia/commons/b/b7/PeaceOut_at_Peace_Centre.jpg",
    "POPCORN": "https://upload.wikimedia.org/wikipedia/commons/f/f9/Popcorn_stall_at_a_Lantern_Festival_celebration_organized_by_the_Yew_Lian_Park_Residents%27_Association%2C_Singapore_-_200609.jpg",
}

# Every image is captioned in the post or its gallery.
CREDITS = {}

# The channel's 2x2 thumbnail grid, in story order: the
# cinema door, the cone served, the street trade, the last pitch.
THUMBNAIL = [
    {"img": "CATHAYNIGHT", "pan": (0.5, 0.5)},
    {"img": "LOVESG", "pan": (0.5, 0.5)},
    {"img": "BRUSH65", "pan": (0.5, 0.5)},
    {"img": "PEACE14", "pan": (0.5, 0.5)},
]

_E = "ease-in-out"

SLIDES = [
    {"img": "CATHAYNIGHT", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Cathay at dusk"},  # 0  title and opening: the snack at the cinema door (13.95s) (s0-1)
    {"img": "LOVESG", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Scooped into a paper cone"},  # 1  the scooping, the twist, the hand-over (15.50s) (s2)
    {"img": "PEACE14", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Two hundred sellers, one stall left"},  # 2  the peak and the count today (10.25s) (s3-4)
    {"img": "CHANA", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The white bean that named it"},  # 3  kacang and puteh; the chickpea (14.85s) (s5-6)
    {"img": "MURUKKU3", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Not only white: the tray's colours"},  # 4  red, green, yellow and white (16.45s) (s7-8)
    {"img": "MURUKKU", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "From Thanjavur, in the 1940s"},  # 5  the trade an import from Tamil Nadu (23.65s) (s9-10)
    {"img": "MURUKKU3", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Five to twenty kinds of kacang"},  # 6  the tray enumerated (27.62s) (s11-12)
    {"img": "CHANA", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Fried in sand from five a.m."},  # 7  the working day begins; sand-frying (14.05s) (s13-14)
    {"img": "MURUKKU3", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Jars, bottles and a steaming cooker"},  # 8  home prep; the soft steamed stock (26.77s) (s15-17)
    {"img": "BRUSH65", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "A page twisted into a cone"},  # 9  the NHB cone of newspaper and exercise books (18.73s) (s18-19)
    {"img": "PEACE14", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The same fold, in white paper"},  # 10  the modern cone at the modern pitch (14.95s) (s20)
    {"img": "LOVESG", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The cone as a heritage exhibit"},  # 11  the only free serving photo: a school day, 2023 (17.02s) (s21)
    {"img": "CATHAY45", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The palaces sold tickets only"},  # 12  1904; the palaces rose; no snacks sold (22.40s) (s22-23)
    {"img": "POPCORN", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Concessions arrive in the 1990s"},  # 13  Vee King Shaw: the Lido had no stand (18.45s) (s24)
    {"img": "CATHAYDAY", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "You bought it outside, from him"},  # 14  until then, the door was the snack bar (9.75s) (s25-26)
    {"img": "CATHAYNIGHT", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The Hoover, and The Cathay"},  # 15  the named pitches begin (7.58s) (s27)
    {"img": "CAPITOL08", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Outside the Capitol's ticket office"},  # 16  the Passage recollection (11.15s) (s28)
    {"img": "BRUSH65", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The 1980 photo sits in an archive"},  # 17  the NAS Odeon photograph, permission-only (14.07s) (s29)
    {"img": "COLLYER65", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Five cents a cone in Tiong Bahru"},  # 18  King's Theatre and the open-air screenings (8.53s) (s30)
    {"img": "QUEENSTOWN", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Schools, pools, parks, match days"},  # 19  the other pitches (16.12s) (s31-32)
    {"img": "MURUKKU3", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Ten cents a cone in 1977"},  # 20  prices for a child's pocket (17.35s) (s33)
    {"img": "LOVESG", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "It survived the tuckshop ban"},  # 21  cooked, dry and slow to spoil (11.72s) (s34)
    {"img": "PLYING14", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Trays balanced on their heads"},  # 22  two hundred at the peak; the head-tray (23.75s) (s35-36)
    {"img": "STREET92", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "From head-tray to pushcart"},  # 23  bicycles, then fixed pitches; the white sarong (16.65s) (s37-38)
    {"img": "COLLYER65", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "A living, but a thin one"},  # 24  remittances and second jobs (17.70s) (s39-40)
    {"img": "QUEENSTOWN", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "A vanishing trade by 1987"},  # 25  the Straits Times headline (11.18s) (s41)
    {"img": "STREET92", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "An itinerant hawker, licensed"},  # 26  the official language; the 1966 Code (13.57s) (s42-43)
    {"img": "BRUSH65", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Dozens fined in the 1974 checks"},  # 27  hygiene checks, island-wide (15.35s) (s44)
    {"img": "COLLYER65", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "1978: no new street licences"},  # 28  the decisive turn; resettlement to 1986 (17.98s) (s45)
    {"img": "STREET92", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Debated in Parliament, 1985"},  # 29  no stall to be resited into (17.60s) (s46-47)
    {"img": "QUEENSTOWN", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Few of the young took it up"},  # 30  decline by retirement, not clearance (15.68s) (s48)
    {"img": "PEACE14", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The last ones rented private ground"},  # 31  the documented modern mechanism (11.15s) (s49)
    {"img": "STREET92", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Only a handful by 2011"},  # 32  the count falls (7.55s) (s50)
    {"img": "PEACE14", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The last pitch: Peace Centre"},  # 33  Nagappan Arumugam, 2005 (18.90s) (s51-52)
    {"img": "BRUSH65", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Third generation: the Moorthys"},  # 34  grandfather at the Hoover; no Hoover photo exists (15.60s) (s53)
    {"img": "MURUKKU3", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Twenty kinds in glass bottles"},  # 35  the cart described (26.15s) (s54)
    {"img": "PEACE14", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Two years of almost no business"},  # 36  the pandemic empties the offices (12.70s) (s55-56)
    {"img": "MURUKKU", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "He borrowed from his father"},  # 37  the house in India; the kampong tab (11.32s) (s57)
    {"img": "PEACE14", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Six months rent-free at the spot"},  # 38  the en bloc closure and the reprieve (13.93s) (s58)
    {"img": "PEACEOUT", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "He moved to a bus interchange"},  # 39  the Toa Payoh kiosk, rent-free from SBS Transit (14.03s) (s59)
    {"img": "CHANA", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "A dollar fifty a cone"},  # 40  the price at Toa Payoh (3.75s) (s60)
    {"img": "PEACEOUT", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Peace Centre closed in 2024"},  # 41  the pitch itself demolished (5.33s) (s61)
    {"img": "PEACE14", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "One of the last few, if not only"},  # 42  the features' hedged count (20.40s) (s62)
    {"img": "LOVESG", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "It still turns up at food events"},  # 43  pop-ups; his children; See how ah (20.75s) (s63-65)
    {"img": "MARLBOROUGH", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The picture palaces' world ends"},  # 44  the multiplex took pitch and snack (18.73s) (s66-67)
    {"img": "MURUKKU3", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Supermarkets and sealed packets"},  # 45  the snack without the man (19.00s) (s68-69)
    {"img": "LOVESG", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "A Vanishing Trades stamp, 2013"},  # 46  memory, packaged (12.65s) (s70-71)
    {"img": "CATHAYDAY", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "The cinema sells the door-snack"},  # 47  Cathay Cineplexes, National Day 2019 (15.00s) (s72)
    {"img": "PEACE14", **{"type": "cover", "zoom": [1.0, 1.06, 1.12], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "Bookable: the kacang puteh station"},  # 48  live stations; the cone survives (20.90s) (s73-74)
    {"img": "CATHAYNIGHT", **{"type": "cover", "zoom": [1.12, 1.06, 1.0], "pan": [[0.5, 0.5], [0.5, 0.5], [0.5, 0.5]]}, "title": "One kiosk still folds the cone"},  # 49  the closing lines (27.75s) (s75-77)
]

SCHEDULE = [
    (0.000, 0), (13.950, 1), (29.450, 2),
    (39.700, 3), (54.550, 4), (71.000, 5),
    (94.650, 6), (122.275, 7), (136.325, 8),
    (163.100, 9), (181.825, 10), (196.775, 11),
    (213.800, 12), (236.200, 13), (254.650, 14),
    (264.400, 15), (271.975, 16), (283.125, 17),
    (297.200, 18), (305.725, 19), (321.850, 20),
    (339.200, 21), (350.925, 22), (374.675, 23),
    (391.325, 24), (409.025, 25), (420.200, 26),
    (433.775, 27), (449.125, 28), (467.100, 29),
    (484.700, 30), (500.375, 31), (511.525, 32),
    (519.075, 33), (537.975, 34), (553.575, 35),
    (579.725, 36), (592.425, 37), (603.750, 38),
    (617.675, 39), (631.700, 40), (635.450, 41),
    (640.775, 42), (661.175, 43), (681.925, 44),
    (700.650, 45), (719.650, 46), (732.300, 47),
    (747.300, 48), (768.200, 49)
]
TOTAL_DURATION = 795.950
TIMING_JSON = "audio/the-kacang-puteh-man-the-paper-cone-at-the-cinema-door.timing.json"

AVATAR = {"ranges": [(0, 30), (-30, None)], "motion": True}
