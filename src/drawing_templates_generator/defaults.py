DEFAULT_SHAPE = "square"


BASE_DEFAULTS = {
    "width": 1920,
    "height": 1080,
    "spacing": 11,
    "columns": 6,
    "page": "a4",
    "dpi": 288,
    "shape": DEFAULT_SHAPE,
    "dont_interlace": True,
    "file_format": "png",
    "stroke_width": 2,
    "stroke_color": "black",
    "fill_color": "white",
    "background_color": "white",
    "equidistant": False,
    "filename": "",
    "footer": False,
    "dont_center": False,
    "number_of_dots": 6,
    "json_output": False,
}


MODE_DEFAULT = {

    "square": {
        "shape": "square",
        "equidistant": False,
        "dont_interlace": True,
        "dont_center": False,
        },

    "circle": {
        "shape": "circle",
        "equidistant": True,
        "dont_interlace": False,
        "dont_center": False,
        },

    "dots": {
        "shape": "dots",
        "stroke_width": 3,
        "number_of_dots": 6,
        "dont_center": False,
        "dont_interlace": None,
        "dont_center": None,
        }
    }

SUPPORTED_FORMATS = ("png", "pdf")
