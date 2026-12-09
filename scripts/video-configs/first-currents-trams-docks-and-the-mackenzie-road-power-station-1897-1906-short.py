# Video config: First Currents (Short, synopsis re-cut).
# Sentences picked from the full narration: 0, 1, 4, 5, 6, 11, 24, 27, 29, 37, 38, 40, 45, 47, 56, 57, 58
# Every photo slide carries a title (Chris, 2026-12-08).
WIDTH, HEIGHT = 1080, 1920

IMAGES = {
    "CECIL": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/84/KITLV_-_79924_-_Kleingrothe%2C_C.J._-_Medan_-_Cecil_Street%2C_Singapore_-_circa_1910.tif/1280px-KITLV_-_79924_-_Kleingrothe%2C_C.J._-_Medan_-_Cecil_Street%2C_Singapore_-_circa_1910.tif.jpg",
    "TPROAD": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/6a/KITLV_-_79925_-_Kleingrothe%2C_C.J._-_Medan_-_Tanjong_Pagar_Road_in_Singapore_-_circa_1910.tif/1280px-KITLV_-_79925_-_Kleingrothe%2C_C.J._-_Medan_-_Tanjong_Pagar_Road_in_Singapore_-_circa_1910.tif.jpg",
    "HARBOUR": "https://upload.wikimedia.org/wikipedia/commons/thumb/a/a0/KITLV_-_79886_-_Kleingrothe%2C_C.J._-_Medan_-_Tanjong_Pagar%2C_harbor_in_Singapore_-_circa_1910.tif/1280px-KITLV_-_79886_-_Kleingrothe%2C_C.J._-_Medan_-_Tanjong_Pagar%2C_harbor_in_Singapore_-_circa_1910.tif.jpg",
    "NEWHARB": "https://upload.wikimedia.org/wikipedia/commons/3/37/Gezicht_op_de_nieuwe_haven_van_Singapore_met_dok_View_of_New_Harbour_Dock._%28titel_op_object%29%2C_RP-F-F01104-Y.jpg",
    "ROAD01": "https://upload.wikimedia.org/wikipedia/commons/a/a8/Singapore._Road_to_Tanjong_Pagar_%28NYPL_Hades-2359714-4044479%29.jpg",
    "TRAM05": "https://upload.wikimedia.org/wikipedia/commons/d/d6/Singapore_Tram_about_1905.png",
    "SERANG": "https://upload.wikimedia.org/wikipedia/commons/6/6e/Electric_Tram_Singapore_about_1910.png",
    "MAP05": "https://upload.wikimedia.org/wikipedia/commons/d/d3/Tram_Map_Singapore_1905.jpg",
    "TANKRD": "https://upload.wikimedia.org/wikipedia/commons/8/8c/Tramway_in_front_of_Tank_Road_Station%2C_Singapore%2C_1906_or_later.jpg",
    "STEAM": "https://upload.wikimedia.org/wikipedia/commons/b/bd/Singapore_steam_tram.jpg",
    "GEYLANG": "https://upload.wikimedia.org/wikipedia/commons/c/cf/Singapore_tram%2C_Gaylang%2C_ca._1907.jpg",
    "THIRD": "https://upload.wikimedia.org/wikipedia/commons/a/a8/Singapore_tram%2C_3rd_class.jpg",
    "NO41": "https://upload.wikimedia.org/wikipedia/commons/4/4a/Singapore_tram_number_41%2C_1925.jpg",
}

SLIDES = [
    {"img": "CECIL", "type": "cover", "title": "First currents", "zoom": [1.0, 1.06, 1.12], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "CECIL", "type": "cover", "title": "An island gone dark", "zoom": [1.12, 1.06, 1.0], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "HARBOUR", "type": "cover", "title": "The pieces join up", "zoom": [1.0, 1.06, 1.12], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "NEWHARB", "type": "cover", "title": "One lamp at the docks", "zoom": [1.12, 1.06, 1.0], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "NEWHARB", "type": "cover", "title": "2,000 candlepower, 1878", "zoom": [1.0, 1.06, 1.12], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "HARBOUR", "type": "cover", "title": "1897: the harbour doubles its day", "zoom": [1.12, 1.06, 1.0], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "TPROAD", "type": "cover", "title": "A station on Mackenzie Road", "zoom": [1.0, 1.06, 1.12], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "TRAM05", "type": "cover", "title": "The first electric trams, 1905", "zoom": [1.12, 1.06, 1.0], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "MAP05", "type": "letterbox", "title": "Six lines", "zoom": [1.0, 1.06, 1.12], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "CECIL", "type": "cover", "title": "Surplus current for the town", "zoom": [1.12, 1.06, 1.0], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "TPROAD", "type": "cover", "title": "The first street lamps, 1906", "zoom": [1.0, 1.06, 1.12], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "SERANG", "type": "cover", "title": "A tram company's surplus", "zoom": [1.12, 1.06, 1.0], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "MAP05", "type": "letterbox", "title": "Two stories merged into one", "zoom": [1.0, 1.06, 1.12], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "CECIL", "type": "cover", "title": "The first public-supply station", "zoom": [1.12, 1.06, 1.0], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "SERANG", "type": "cover", "title": "Built to move trams", "zoom": [1.0, 1.06, 1.12], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "GEYLANG", "type": "cover", "title": "A London tram company", "zoom": [1.12, 1.06, 1.0], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
    {"img": "CECIL", "type": "cover", "title": "Somebody's surplus current", "zoom": [1.0, 1.06, 1.12], "pan": [(0.5, 0.5), (0.5, 0.5), (0.5, 0.5)]},
]

SCHEDULE = [
    (0.0, 0),
    (7.75, 1),
    (14.45, 2),
    (28.73, 3),
    (33.08, 4),
    (47.01, 5),
    (61.69, 6),
    (77.89, 7),
    (88.14, 8),
    (102.19, 9),
    (113.57, 10),
    (123.67, 11),
    (127.95, 12),
    (144.02, 13),
    (155.87, 14),
    (162.2, 15),
    (171.7, 16),
]
TOTAL_DURATION = 177.05
TIMING_JSON = "audio/first-currents-trams-docks-and-the-mackenzie-road-power-station-1897-1906-short.timing.json"

BURN_CAPTIONS = True
CAPTION_FONT_RATIO = 0.032
CAPTION_MAX_WIDTH_FRAC = 0.86
CAPTION_Y_FRAC = 0.70

THUMBNAIL = [
    {"img": "CECIL", "type": "cover", "pan": (0.5, 0.5)},
    {"img": "TPROAD", "type": "cover", "pan": (0.5, 0.5)},
    {"img": "SERANG", "type": "cover", "pan": (0.5, 0.5)},
    {"img": "NEWHARB", "type": "cover", "pan": (0.5, 0.5)},
]
