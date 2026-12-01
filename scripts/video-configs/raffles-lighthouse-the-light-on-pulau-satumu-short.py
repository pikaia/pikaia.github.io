"""Raffles Lighthouse: The Light on Pulau Satumu - Short config.

Built with: python scripts/build_short_audio.py raffles-lighthouse-the-light-on-pulau-satumu 1,4,9,17,18,23,28,32,43,44,52,61,69,73,80
(15 sentences, 164.80s - under the 3-minute Shorts ceiling, over the
1-minute floor.)

The post's points, and the sentences that carry each:
1. Two granite lighthouses; only one is famous. (s1)
2. Second-oldest, still kept, and visitable. (s4)
3. Proposed in July 1838 for the western entrance. (s9)
4. Thomson's foreman designed the second light. (s17)
5. Foundation stone laid 24 May 1854. (s18)
6. Built with Indian convict labour. (s23)
7. Lit by the end of 1855; the western door had its light. (s28)
8. Satumu: satu + tumu, one-tree island. (s32)
9. Solar-powered rotating beacon since 1988. (s43)
10. Today's light: three white flashes every 20 seconds. (s44)
11. Still staffed: two keepers on the island. (s52)
12. The reef: monitoring since 2005. (s61)
13. A test bed for tidal energy. (s69)
14. Regular tours since January 2022. (s73)
15. The closing line. (s80)

Compression casualties, noted honestly: the disputed first-lit
date itself (s28 carries the settled outcome), the island's
twenty-fold growth, the keepers' 10-day rotation detail, the
museum, and the three rebuilds of the light (s43 carries the
solar endpoint). The spine (two doors, the proposal, the
foreman, the stone, the convicts, the name, the keepers, the
reef, the energy trials, the tours, the closing) is intact.

Every slide is letterboxed and carries its photo title, as in
the main config. All Short titles are 42 characters or under.
All four THUMBNAIL keys (HERO, WHOLE, WORM, JACK2) are in IMAGES
and each is used by a slide.
"""

WIDTH, HEIGHT = 1080, 1920

IMAGES = {
    "HERO": "https://upload.wikimedia.org/wikipedia/commons/c/cd/Pulau_Satumu%2C_Singapore_-_20110227-03.jpg",
    "WHOLE": "https://upload.wikimedia.org/wikipedia/commons/1/1a/Pulau_Satumu%2C_Singapore_-_20110227-01.jpg",
    "MAP": "https://upload.wikimedia.org/wikipedia/commons/9/9d/Raffles_Lighthouse_locator_map.png",
    "WORM": "https://upload.wikimedia.org/wikipedia/commons/0/07/Raffles_Lighthouse_%2814946059715%29.jpg",
    "JACK2": "https://upload.wikimedia.org/wikipedia/commons/a/ad/Pulau_Satumu%2C_Singapore_-_20110227-02.jpg",
    "FLOAT": "https://upload.wikimedia.org/wikipedia/commons/9/90/Raffles_Lighthouse.jpg",
    "GLAZE": "https://upload.wikimedia.org/wikipedia/commons/d/df/Lattice_frames_for_glass_housing%2C_Raffles_Lighthouse_%2814942794381%29.jpg",
    "PANO": "https://upload.wikimedia.org/wikipedia/commons/d/da/Western_Islands%2C_panorama%2C_Nov_06.jpg",
    "SENANG": "https://upload.wikimedia.org/wikipedia/commons/7/75/Pulau_Senang.jpg",
    "JETTY": "https://upload.wikimedia.org/wikipedia/commons/9/93/Raffles_Lighthouse%2C_Singapore_-_20140720.jpg",
}

CREDITS = {}

_E = "ease-in-out"
_LB = {"type": "letterbox", "zoom": [1.0, 1.03, 1.06], "pan": [(0.5, 0.5)]*3, "ease": _E}

SLIDES = [
    {"img": "HERO", **_LB, "title": "Two lighthouses, one forgotten"},  # 0 (s1) (8.03s)
    {"img": "WHOLE", **_LB, "title": "Still kept by two keepers"},  # 1 (s4) (11.60s)
    {"img": "MAP", **_LB, "title": "Proposed in 1838"},  # 2 (s9) (15.40s)
    {"img": "WORM", **_LB, "title": "Thomson's foreman designed it"},  # 3 (s17) (4.95s)
    {"img": "JACK2", **_LB, "title": "Foundation stone, 24 May 1854"},  # 4 (s18) (21.05s)
    {"img": "FLOAT", **_LB, "title": "Built with convict labour"},  # 5 (s23) (21.52s)
    {"img": "HERO", **_LB, "title": "Lit by the end of 1855"},  # 6 (s28) (8.45s)
    {"img": "MAP", **_LB, "title": "Satumu: one-tree island"},  # 7 (s32) (10.20s)
    {"img": "GLAZE", **_LB, "title": "Solar-powered since 1988"},  # 8 (s43) (8.57s)
    {"img": "HERO", **_LB, "title": "Three flashes every 20 seconds"},  # 9 (s44) (4.97s)
    {"img": "JACK2", **_LB, "title": "Still staffed today"},  # 10 (s52) (5.90s)
    {"img": "PANO", **_LB, "title": "A reef scientists study"},  # 11 (s61) (13.38s)
    {"img": "SENANG", **_LB, "title": "A test bed for tidal power"},  # 12 (s69) (6.62s)
    {"img": "WHOLE", **_LB, "title": "You can visit: tours run"},  # 13 (s73) (12.47s)
    {"img": "JETTY", **_LB, "title": "The western door, still lit"},  # 14 (s80) (11.68s)
]

SCHEDULE = [
    (0, 0), (8.025, 1), (19.625, 2),
    (35.025, 3), (39.975, 4), (61.025, 5),
    (82.55, 6), (91, 7), (101.2, 8),
    (109.775, 9), (114.75, 10), (120.65, 11),
    (134.025, 12), (140.65, 13), (153.125, 14),
]
TOTAL_DURATION = 164.800
TIMING_JSON = "audio/raffles-lighthouse-the-light-on-pulau-satumu-short.timing.json"

BURN_CAPTIONS = True
CAPTION_FONT_RATIO = 0.032
CAPTION_MAX_WIDTH_FRAC = 0.86
CAPTION_Y_FRAC = 0.70
