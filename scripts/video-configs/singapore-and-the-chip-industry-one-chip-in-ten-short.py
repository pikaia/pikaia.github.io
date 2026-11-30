"""Singapore and the Chip Industry: One Chip in Ten - Short config.

Synopsis pick of 13 sentences (176.38s of 907.65s): one in ten (s1); the 1968
rush (s6); Rollei's closure (s26); the first fab, 1984 (s30); Chartered the
champion (s34); the 2001 crash (s41); the Abu Dhabi sale (s44); DRAM becomes
Micron (s55); 98% of Micron's NAND (s59); packaging the bottleneck (s68);
Silicon Box (s71); the count today (s76); the closing line (s80). The SSMC
joint-venture beat is carried by s55's "same model" turn and the SSMC hero
frame; assembly's workbench by s6/s68. JURONG64 is in IMAGES only because
step 8.3 validates the main config's THUMBNAIL grid against this file too.
"""

WIDTH, HEIGHT = 1080, 1920

IMAGES = {
    "SSMC": "https://upload.wikimedia.org/wikipedia/commons/1/1d/SSMC_Lobby.jpg",
    "FAIRDIE": "https://upload.wikimedia.org/wikipedia/commons/c/cf/Fairchild_uA741_opamp_6920.jpg",
    "ROLLEI": "https://upload.wikimedia.org/wikipedia/commons/d/d7/Rollei_35T_Singapore_back.jpg",
    "STSTILL": "https://upload.wikimedia.org/wikipedia/commons/d/d1/How_ST_designs_and_manufactures_semiconductor_devices_-_screenshot_1.png",
    "LADDER": "https://upload.wikimedia.org/wikipedia/commons/6/66/Wafers_from_2_to_8_Inches_01.jpg",
    "SPINCOAT": "https://upload.wikimedia.org/wikipedia/commons/5/5d/Photoresist_spin_coating.jpg",
    "JURONGISLE": "https://upload.wikimedia.org/wikipedia/commons/a/a8/Jurong_Island%2C_Singapore_-_20110227-01.jpg",
    "INGOT": "https://upload.wikimedia.org/wikipedia/commons/6/6a/Monocrystalline_silicon_ingot.jpg",
    "CLEANROOM": "https://upload.wikimedia.org/wikipedia/commons/5/50/Clean_room.jpg",
    "WAFER200": "https://upload.wikimedia.org/wikipedia/commons/5/55/200mm_Si_Wafer.png",
    "SILICONBOX": "https://upload.wikimedia.org/wikipedia/commons/5/57/Silicon-box-singapore-tampines.jpg",
    "JURONGPANO": "https://upload.wikimedia.org/wikipedia/commons/e/ee/Jurong_Industrial_Estate_and_Jurong_Island%2C_panorama%2C_Nov_06.jpg",
    "SILICONBOXRD": "https://upload.wikimedia.org/wikipedia/commons/c/cc/Silicon_Box%27s_Tampines_Factory_-_Exterior_View_From_Road.jpg",
    "JURONG64": "https://upload.wikimedia.org/wikipedia/commons/0/04/Signs_pointing_to_Jurong_Industrial_Estate_in_Singapore_June_1964.jpg",
}

CREDITS = {}

_E = "ease-in-out"
_LB = {"type": "letterbox", "zoom": [1.0, 1.03, 1.06], "pan": [(0.5, 0.5)]*3, "ease": _E}

SLIDES = [
    {"img": "SSMC", **_LB, "title": "One in ten chips: made in Singapore"},  # s1 (4.58s)
    {"img": "FAIRDIE", **_LB, "title": "Fairchild, TI and HP followed"},  # s6 (9.12s)
    {"img": "ROLLEI", **_LB, "title": "Rollei's plants closed in 1981"},  # s26 (8.32s)
    {"img": "STSTILL", **_LB, "title": "The first fab: Ang Mo Kio, 1984"},  # s30 (21.35s)
    {"img": "LADDER", **_LB, "title": "Chartered: the national champion"},  # s34 (8.38s)
    {"img": "SPINCOAT", **_LB, "title": "2001: fabs at 22 per cent"},  # s41 (23.70s)
    {"img": "JURONGISLE", **_LB, "title": "Sold to Abu Dhabi in 2009"},  # s44 (18.27s)
    {"img": "INGOT", **_LB, "title": "The DRAM plant became Micron's"},  # s55 (15.07s)
    {"img": "CLEANROOM", **_LB, "title": "98% of Micron's NAND is made here"},  # s59 (12.62s)
    {"img": "WAFER200", **_LB, "title": "Packaging became the bottleneck"},  # s68 (7.33s)
    {"img": "SILICONBOX", **_LB, "title": "Silicon Box: home-grown packager"},  # s71 (17.98s)
    {"img": "JURONGPANO", **_LB, "title": "One in ten, a fifth of equipment"},  # s76 (18.02s)
    {"img": "SILICONBOXRD", **_LB, "title": "Made in Singapore, in effect"},  # s80 (11.62s)
]

SCHEDULE = [
    (0, 0), (4.575, 1), (13.7, 2),
    (22.025, 3), (43.375, 4), (51.75, 5),
    (75.45, 6), (93.725, 7), (108.8, 8),
    (121.425, 9), (128.75, 10), (146.725, 11),
    (164.75, 12),
]

TOTAL_DURATION = 176.375
TIMING_JSON = "audio/singapore-and-the-chip-industry-one-chip-in-ten-short.timing.json"
AVATAR = {"ranges": [(0, 30), (-30, None)], "motion": True}
BURN_CAPTIONS = True
CAPTION_FONT_RATIO = 0.032
CAPTION_MAX_WIDTH_FRAC = 0.86
CAPTION_Y_FRAC = 0.70
