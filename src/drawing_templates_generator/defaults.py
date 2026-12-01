MODE_DEFAULT = {

    "square": {
        "shape": "square",
        "equidistant": False,
        "dont_interlace": True,
        },

    "circle": {
        "shape": "circle",
        "equidistant": True,
        "dont_interlace": False,
        },

    "dots": {
        "shape": "dots",
        "stroke_width": 2,
        "number_of_dots": 6,
        }
    }

DEFAULT_WIDTH = 1200
DEFAULT_HEIGHT = 2000
DEFAULT_SPACING = 11
DEFAULT_COLUMNS = 6
DEFAULT_PAGE = "a4"
DEFAULT_RESOLUTION = 288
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
DEFAULT_JSON = False


attribute_dict = {
    "width": DEFAULT_WIDTH,
    "height": DEFAULT_HEIGHT,
    "spacing": DEFAULT_SPACING,
    "columns": DEFAULT_COLUMNS,
    "page": DEFAULT_PAGE,
    "resolution": DEFAULT_RESOLUTION,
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
    "number_of_dots": DEFAULT_NUMBER_OF_DOTS
}

