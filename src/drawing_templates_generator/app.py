import json
import os

DEBUG = True if os.environ.get("DEBUG") else False

from wand.image import Image
from wand.drawing import Drawing
#  from wand.color import Color
from wand.image import PAPERSIZE_MAP

from .misc import (
        ATTRIBUTES,
        create_filename,
        is_pair,
        )

from .functions import (
        get_line_size,
        get_square_size,
        get_max_lines,
        )

from .functions import (
        get_square_geometry,
        get_circle_geometry,
        get_random_dot_geometry,
        )

from .misc import (
        resolve_options
        )

from .defaults import (
    DEFAULT_WIDTH,
    DEFAULT_HEIGHT,
    DEFAULT_SPACING,
    DEFAULT_COLUMNS,
    DEFAULT_PAGE,
    #  DEFAULT_RESOLUTION,
    DEFAULT_DPI,
    DEFAULT_SHAPE,
    #  DEFAULT_DONT_INTERLACE,
    #  DEFAULT_NUMBER_OF_DOTS,
    DEFAULT_FILE_FORMAT,
    DEFAULT_STROKE_WIDTH,
    DEFAULT_STROKE_COLOR,
    DEFAULT_FILL_COLOR,
    DEFAULT_BACKGROUND_COLOR,
    #  DEFAULT_EQUIDISTANT,
    DEFAULT_FILENAME,
    DEFAULT_FOOTER,
    #  DEFAULT_DONT_CENTER,
    #  DEFAULT_JSON_OUTPUT,
    BASE_DEFAULTS,
)


class DrawingTemplatesGenerator:

    #  def __init__(self, width=DEFAULT_WIDTH, height=DEFAULT_HEIGHT,
    #               spacing=DEFAULT_SPACING, columns=DEFAULT_COLUMNS,
    #               page=DEFAULT_PAGE,
    #               resolution=DEFAULT_RESOLUTION, shape=DEFAULT_SHAPE,
    #               dont_interlace=DEFAULT_DONT_INTERLACE,
    #               file_format=DEFAULT_FILE_FORMAT,
    #               stroke_width=DEFAULT_STROKE_WIDTH,
    #               stroke_color=DEFAULT_STROKE_COLOR,
    #               fill_color=DEFAULT_FILL_COLOR,
    #               background_color=DEFAULT_BACKGROUND_COLOR,
    #               equidistant=DEFAULT_EQUIDISTANT,
    #               number_of_dots=DEFAULT_NUMBER_OF_DOTS,
    #               filename=DEFAULT_FILENAME,
    #               footer=DEFAULT_FOOTER,
    #               dont_center=DEFAULT_DONT_CENTER,
    #               json_output=DEFAULT_JSON,
    #               dpi=None):
    #               #  json_output=DEFAULT_JSON, **kwargs):
    #  def __init__(self, **kwargs):
        #  print(kwargs)
    #  def __init__(self, width=DEFAULT_WIDTH, height=DEFAULT_HEIGHT,
    #               spacing=DEFAULT_SPACING, columns=DEFAULT_COLUMNS,
    #               page=DEFAULT_PAGE, dpi=DEFAULT_DPI,
    #               shape=DEFAULT_SHAPE, dont_interlace=None,
    #               file_format=DEFAULT_FILE_FORMAT,
    #               stroke_width=None,
    #               stroke_color=None,
    #               fill_color=None,
    #               background_color=None,
    #               equidistant=None,
    #               number_of_dots=None,
    #               filename=DEFAULT_FILENAME,
    #               footer=DEFAULT_FOOTER,
    #               dont_center=None,
    #               json_output=None,
    #               ):

    def __init__(self,
                 width=None,
                 height=None,
                 spacing=None,
                 columns=None,
                 page=None,
                 dpi=None,
                 shape=DEFAULT_SHAPE,
                 dont_interlace=None,
                 file_format=None,
                 stroke_width=None,
                 stroke_color=None,
                 fill_color=None,
                 background_color=None,
                 equidistant=None,
                 number_of_dots=None,
                 filename=None,
                 footer=None,
                 dont_center=None,
                 json_output=None,
             ):

        params = {k: v for k, v in locals().items() if k != "self"}
        resolved = resolve_options(**params)

        for key, value in resolved.items():
            setattr(self, key, value)

        #  resolved = resolve_options(
        #          shape=shape,
        #          stroke_width=stroke_width,
        #          stroke_color=stroke_color,
        #          fill_color=fill_color,
        #          background_color=background_color,
        #          dont_interlace=dont_interlace,
        #          equidistant=equidistant,
        #          number_of_dots=number_of_dots,
        #          dont_center=dont_center,
        #          json_output=json_output,
        #          )


        if self.file_format == "pdf" and self.dpi:
            resolution_factor = self.dpi / 72
            self.resolution_factor = resolution_factor
            page_w, page_h = PAPERSIZE_MAP[self.page]  # this size is for 72dpi
            width = int(page_w * resolution_factor)
            height = int(page_h * resolution_factor)

        #  self.width = width
        #  self.height = height
        #  self.spacing = spacing
        #  self.columns = columns
        #  self.page = page
        #  self.dpi = dpi
        #  self.shape = shape

        #  self.dont_interlace = resolved["dont_interlace"]
        self.interlace = not self.dont_interlace

        #  self.file_format = file_format

        #  self.stroke_width = resolved["stroke_width"]
        #  self.stroke_color = resolved["stroke_color"]
        #  self.fill_color = resolved["fill_color"]
        #  self.background_color = resolved["background_color"]

        #  stroke_width = self.stroke_width
        #  stroke_color = self.stroke_color
        #  fill_color = self.fill_color
        #  background_color = self.background_color

        #  self.equidistant = resolved["equidistant"]
        #  self.number_of_dots = resolved["number_of_dots"]
        #  self.filename = filename
        #  self.footer = footer

        #  dont_center = resolved["dont_center"]
        #  self.dont_center = dont_center
        dont_center = self.dont_center

        #  json_output = resolved["json_output"]
        #  self.json_output = json_output
        #  json_output = self.json_output

        self.drawing = Drawing()

        self.image = Image(width=self.width,
                           height=self.height,
                           background=self.background_color)

        self.drawing.fill_color = self.fill_color
        self.drawing.stroke_color = self.stroke_color
        self.drawing.stroke_width = self.stroke_width

        #  dont_center = resolved["dont_center"]

        #  self.square_size = get_square_size(page_size=width, spacing=spacing,
        #                                     columns=columns)
        self.square_size = get_square_size(page_size=self.width,
                                           spacing=self.spacing,
                                           columns=self.columns)

        self.line_size = get_line_size(square_size=self.square_size,
                                       spacing=self.spacing,
                                       equidistant=self.equidistant)

        self.lines = get_max_lines(page_height=self.height,
                                   spacing=self.spacing,
                                   line_size=self.line_size)

        square_size = self.square_size
        line_size = self.line_size
        lines = self.lines

        if dont_center:
            self.vertical_offset = 0
        else:
            self.vertical_offset = (self.height -
                                    (self.lines * self.line_size)) /2

        self.squares = [(x+1, y+1)
                        for x in range(self.columns)
                        for y in range(self.lines)]

        self.squares_coordinates = dict()
        self.circles_coordinates = dict()


    def write_file(self, filename=None):
        #  filename = self.filename
        #  file_format = self.file_format

        #  if filename == "" and self.filename == "":
        if not filename:
            filename = self.filename or self.generate_filename()

        self.filename = filename

        self.image.save(filename=filename)

        if os.path.isfile(filename):
            #  print("Created", file_format, "file", filename)
            return True
        else:
            raise Exception(f"Couldn't create file `{filename}`.")

    def do_draw(self):
        shape = self.shape

        if shape == "square":
            self.draw_square()

        elif shape == "circle":
            self.draw_circle()

        elif shape == "dots":
            self.draw_dots()

        else:
            raise Exception(f"Unknown `shape` '{shape}'")

        self.drawing(self.image)

    def draw_square(self):
        squares = self.squares
        spacing = self.spacing
        square_size = self.square_size

        columns = self.columns

        dont_interlace = self.dont_interlace
        interlace = self.interlace
        line_size = self.line_size

        equidistant = self.equidistant
        vertical_offset = self.vertical_offset

        for square_x, square_y in squares:

            square_data = dict(x=square_x,
                               y=square_y,
                               spacing=spacing,
                               square_size=square_size)

            if is_pair(square_y) and (square_x == columns) and interlace:
                continue


            square_geometry = get_square_geometry(**square_data,
                                                  dont_interlace=dont_interlace,
                                                  line_size=line_size,
                                                  equidistant=equidistant,
                                                  vertical_offset=vertical_offset)

            self.squares_coordinates.update({(square_x, square_y):
                                             square_geometry})

            self.drawing.rectangle(**square_geometry)


    def draw_circle(self):
        #  DEBUG = True

        squares = self.squares
        spacing = self.spacing
        square_size = self.square_size

        columns = self.columns

        dont_interlace = self.dont_interlace
        interlace = self.interlace
        line_size = self.line_size

        equidistant = self.equidistant
        vertical_offset = self.vertical_offset

        for square_x, square_y in squares:
            square_data = dict(x=square_x,
                               y=square_y,
                               spacing=spacing,
                               square_size=square_size)

            #  if is_pair(square_y) and ((square_x) == columns) and not dont_interlace:
            if is_pair(square_y) and ((square_x) == columns) and interlace:
                continue


            sq2 = get_square_geometry(**square_data,
                                                  dont_interlace=dont_interlace,
                                                  line_size=line_size,
                                                  equidistant=equidistant,
                                                  vertical_offset=vertical_offset)
            circ2 = {
                    "origin": (
                        (sq2['left']+sq2['right']) / 2,
                        (sq2['top']+sq2['bottom']) / 2,
                    ),
                    "perimeter": (
                        (sq2['left']+sq2['right']) / 2,
                        sq2['top'],
                    ),
            }

            circle_geometry = get_circle_geometry(**square_data,
                                                  dont_interlace=dont_interlace,
                                                  line_size=line_size,
                                                  equidistant=equidistant,
                                                  vertical_offset=vertical_offset)

            self.circles_coordinates.update({(square_x, square_y):
                                              circle_geometry})
            if DEBUG:
                square_geometry = get_square_geometry(**square_data,
                                                      dont_interlace=dont_interlace,
                                                      line_size=line_size,
                                                      equidistant=equidistant,
                                                      vertical_offset=vertical_offset)

                self.squares_coordinates.update({(square_x, square_y):
                                                 square_geometry})

                self.draw_debug(square_data, dont_interlace, line_size,
                                equidistant, vertical_offset)

            self.drawing.circle(**circle_geometry) # origin, perimeter
            #  self.drawing.circle(**circ2) # origin, perimeter

    def draw_dots(self):

        #  drawing = self.drawing
        width = self.width
        height = self.height
        stroke_width = self.stroke_width

        for _ in range(self.number_of_dots):
            random_dot_geometry = get_random_dot_geometry(width, height,
                                                          stroke_width)
            self.drawing.circle(**random_dot_geometry) # origin, perimeter

    def draw_debug(self, square_data, dont_interlace, line_size, equidistant,
                   vertical_offset):

        square_geometry = get_square_geometry(**square_data,
                                              dont_interlace=dont_interlace,
                                              line_size=line_size,
                                              equidistant=equidistant,
                                              vertical_offset=vertical_offset)

        self.drawing.rectangle(**square_geometry)

    def generate_json(self):# type: ignore
        self.generate_attribute_dict()
        self.attribute_json = json.dumps(self.attribute_dict)

        return self.attribute_json

    def generate_text(self):
        self.generate_attribute_dict()
        self.attribute_text = ATTRIBUTES.format(**self.attribute_dict)

        return self.attribute_text

    def generate_filename(self):
        shape = self.shape
        file_format = self.file_format

        filename = create_filename(prefix=shape, extension=file_format)

        self.filename = filename
        return self.filename

    def generate_image_blob(self, output=False):
        self.png = self.image.make_blob(format="png")

        if output:
            return self.png

    def generate_attribute_dict(self):
        #  attribute_dict = {
        #      "width": self.width,
        #      "height": self.height,
        #      "spacing": self.spacing,
        #      "columns": self.columns,
        #      "page": self.page,
        #      "dpi": self.dpi,
        #      "shape": self.shape,
        #      "dont_interlace": self.dont_interlace,
        #      "file_format": self.file_format,
        #      "stroke_width": self.stroke_width,
        #      "stroke_color": self.stroke_color,
        #      "fill_color": self.fill_color,
        #      "background_color": self.background_color,
        #      "equidistant": self.equidistant,
        #      "filename": self.filename,
        #      "footer": self.footer,
        #      "dont_center": self.dont_center,
        #      "number_of_dots": self.number_of_dots,
        #  }
        self.attribute_dict = { key: getattr(self, key) for key in BASE_DEFAULTS }
        #  self.attribute_dict = attribute_dict
        return self.attribute_dict

