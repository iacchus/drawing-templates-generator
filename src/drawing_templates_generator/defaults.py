DEFAULT_SHAPE = "square"

BASE_DEFAULTS = {
    "width": 1920,
    "height": 1080,
    "spacing": 11,
    "columns": 6,
    "page": "a4",
    #  "resolution": DEFAULT_RESOLUTION,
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
        "stroke_width": 2,
        "number_of_dots": 6,
        "dont_center": False,
        }
    }

#  DEFAULT_WIDTH = 1200
#  DEFAULT_HEIGHT = 2000
DEFAULT_WIDTH = 1920
DEFAULT_HEIGHT = 1080
DEFAULT_SPACING = 11
DEFAULT_COLUMNS = 6
DEFAULT_PAGE = "a4"
#  DEFAULT_RESOLUTION = 288
DEFAULT_DPI = 288
DEFAULT_SHAPE = "square"
DEFAULT_DONT_INTERLACE = None
DEFAULT_NUMBER_OF_DOTS = 6
DEFAULT_FILE_FORMAT = "png"
DEFAULT_STROKE_WIDTH = 2
DEFAULT_STROKE_COLOR = "black"
DEFAULT_FILL_COLOR = "white"
DEFAULT_BACKGROUND_COLOR = "white"
DEFAULT_EQUIDISTANT = None
#  DEFAULT_EQUIDISTANT = True
#  DEFAULT_EQUIDISTANT = get_mode_default(mode=MODE, option="equidistant")
DEFAULT_FILENAME = ""
DEFAULT_FOOTER = ""
DEFAULT_DONT_CENTER = False
DEFAULT_JSON_OUTPUT = False


attribute_dict = {
    "width": DEFAULT_WIDTH,
    "height": DEFAULT_HEIGHT,
    "spacing": DEFAULT_SPACING,
    "columns": DEFAULT_COLUMNS,
    "page": DEFAULT_PAGE,
    #  "resolution": DEFAULT_RESOLUTION,
    "dpi": DEFAULT_DPI,
    "shape": DEFAULT_SHAPE,
    "dont_interlace": DEFAULT_DONT_INTERLACE,
    "file_format": DEFAULT_FILE_FORMAT,
    "stroke_width": DEFAULT_STROKE_WIDTH,
    "stroke_color": DEFAULT_STROKE_COLOR,
    "fill_color": DEFAULT_FILL_COLOR,
    "background_color": DEFAULT_BACKGROUND_COLOR,
    "equidistant": DEFAULT_EQUIDISTANT,
    "filename": DEFAULT_FILENAME,
    "footer": DEFAULT_FOOTER,
    "dont_center": DEFAULT_DONT_CENTER,
    "number_of_dots": DEFAULT_NUMBER_OF_DOTS,
    "json_output": DEFAULT_JSON_OUTPUT
}

