#  import glob
#  import json
#  import math
import os
#  import random

import click

#  from wand.image import Image
from wand.image import PAPERSIZE_MAP
#  from wand.drawing import Drawing
#  from wand.color import Color

from ._version import __version__

from .options import (
        width_option,
        height_option,
        spacing_option,
        columns_option,
        page_option,
        dpi_option,
        square_option,
        circle_option,
        dots_option,
        number_of_dots_option,
        dont_interlace_option,
        equidistant_option,
        png_option,
        pdf_option,
        stroke_width_option,
        stroke_color_option,
        fill_color_option,
        background_color_option,
        filename_option,
        footer_option,
        dont_center_option,
        json_option,
        epilog
        )

from .app import DrawingTemplatesGenerator

DEBUG = True if os.environ.get("DEBUG") else False

#  ATTRIBUTES = """
#  Width: {width}
#  Height: {height}
#  Spacing: {spacing}
#  Columns: {columns}
#  Resolution: {resolution}
#  Shape: {shape}
#  Don't Interlace: {dont_interlace}
#  File Format: {file_format}
#  Stroke Width: {stroke_width}
#  Stroke Color: {stroke_color}
#  Fill Color: {fill_color}
#  Background Color: {background_color}
#  Equidistant: {equidistant}
#  Filename: {filename}
#  Footer: {footer}
#  Don't Center (vertically): {dont_center}
#  """


#  def get_filename_number(filename):
#      filename_without_extension = filename.split(".")[0]
#      number = filename_without_extension.split("-")[1]
#
#      return number if number.isdecimal() else -1


#  def create_filename(prefix, extension):
#
#      if DEBUG:
#          filename = f"{prefix}-debug.{extension}"
#          return filename
#
#      filename_wildcard = f"{prefix}-*.{extension}"
#      files = glob.glob(filename_wildcard)
#      numbers = [int(get_filename_number(filename)) for filename in files]
#      next_number = 0
#      if numbers:
#          next_number = max(numbers) + 1
#      next_number_str = str(next_number).zfill(3)
#      filename = f"{prefix}-{next_number_str}.{extension}"
#      return filename


#  def get_line_size(square_size, spacing, equidistant):
#
#      if equidistant:
#          alpha_angle_degrees = 30
#          cosene = math.cos(math.radians(alpha_angle_degrees))
#          hypotenuse = square_size + spacing
#
#          # cos alpha = b/c
#          #  b = c * cos alpha
#          line_size = hypotenuse * cosene
#
#      else:
#          line_size = square_size + spacing
#
#      return line_size


#  def random_dot(drawing, width, height, stroke_width):
#      x = random.randint(a=0, b=width-1)
#      y = random.randint(a=0, b=height-1)
#
#      origin_x = x
#      origin_y = y
#      perimeter_x = x-stroke_width/2
#      perimeter_y = y
#
#      drawing.circle(origin=(origin_x, origin_y), perimeter=(perimeter_x, perimeter_y))


#  def get_square_geometry(x, y, spacing, square_size, dont_interlace,
#                          equidistant, vertical_offset):
#      line_size = get_line_size(square_size=square_size, spacing=spacing,
#                                equidistant=equidistant)
#
#      interlacing_offset = (square_size/2) if (y % 2 == 0) \
#                                              and not dont_interlace else 0
#      left = spacing * x + (x-1)*square_size + interlacing_offset
#      if equidistant:
#          top = spacing + (y-1)*line_size
#      else:
#          if y == 1:
#              top = spacing
#          else:
#              top = spacing + (y-1) * line_size
#
#      right = spacing * x + interlacing_offset + (x)*square_size  # FIXME: ioffset order
#      if equidistant:
#          bottom = spacing + (y)*line_size
#      else:
#          if y == 1:
#              bottom = spacing + square_size
#          else:
#              bottom = spacing + (y-1) * line_size + square_size
#
#      geometry = dict(
#              left=left,
#              top=top + vertical_offset,
#              right=right,
#              bottom=bottom + vertical_offset
#              )
#
#      return geometry


#  def get_circle_geometry(x, y, spacing, square_size, dont_interlace,
    #                      equidistant, vertical_offset):
    #  line_size = get_line_size(square_size=square_size, spacing=spacing,
    #                            equidistant=equidistant)
    #
    #  interlacing_offset = (square_size/2) if (y % 2 == 0) \
    #                                          and not dont_interlace else 0
    #  left = spacing * x + (x-1)*square_size + interlacing_offset
    #  if equidistant:
    #      top = spacing + (y-1)*line_size
    #      #  top = spacing + (y-1)*line_size + 4  # FIXME: this +4
    #  else:
    #      top = spacing * y + (y-1)*square_size
    #
    #  #  origin_x = left + (square_size/2)
    #  #  origin_y = top + (square_size/2)
    #  origin_x = left + (square_size/2)
    #  origin_y = top + (square_size/2) + (vertical_offset) - spacing
    #
    #  #  perimeter_x = left + (square_size/2)
    #  #  perimeter_y = top
    #  perimeter_x = left + (square_size/2)
    #  #  perimeter_x = left + (square_size/2) + (vertical_offset)
    #  perimeter_y = top + (vertical_offset) - spacing
    #  #  perimeter_y = top
    #
    #  #  perimeter_y = top + vertical_offset
    #
    #  geometry = dict(
    #          origin=(origin_x, origin_y),
    #          perimeter=(perimeter_x, perimeter_y)
    #          )
    #
#      return geometry


#  def get_square_size(page_size, spacing, columns):
#      outer_margin = spacing * 2
#      intermediary_total_padding = ((columns-1) * spacing)
#      spacing_total_size = outer_margin + intermediary_total_padding
#      square_total_size = page_size - spacing_total_size
#      square_size = square_total_size / columns
#
#      return square_size


#  def get_max_lines(page_height, spacing, line_size):
#      page_height_without_outer_margins = page_height - (spacing*2)
#      max_lines = int(page_height_without_outer_margins / line_size)  # floor
#
#      return max_lines



#  class DrawingTemplatesGenerator:
#
#      def __init__(self, width, height, spacing, columns, resolution, shape,
#                   dont_interlace, file_format, stroke_width, stroke_color,
#                   fill_color, background_color, equidistant, number_of_dots,
#                   filename, footer, dont_center, json_output):
#
#          self.width = width
#          self.height = height
#          self.spacing = spacing
#          self.columns = columns
#          self.resolution = resolution
#          self.shape = shape
#
#          self.dont_interlace = dont_interlace
#          self.file_format = file_format
#
#          self.stroke_width = stroke_width
#          self.stroke_color = stroke_color
#          self.fill_color = fill_color
#          self.background_color = background_color
#
#          self.equidistant = equidistant
#          self.number_of_dots = number_of_dots
#          self.filename = filename
#          self.footer = footer
#          self.dont_center = dont_center
#          self.json_output = json_output
#
#          self.drawing = Drawing()
#
#          self.img = Image(width=width, height=height,
#                           background=background_color)
#
#          self.drawing.fill_color = fill_color
#          self.drawing.stroke_color = stroke_color
#          self.drawing.stroke_width = stroke_width
#
#          self.square_size = get_square_size(page_size=width, spacing=spacing,
#                                             columns=columns)
#
#          self.line_size = get_line_size(self.square_size, spacing, equidistant)
#
#          self.lines = get_max_lines(page_height=height, spacing=spacing,
#                                     line_size=self.line_size)
#
#          #  vertical_offset = (height % square_size) / 2
#          if dont_center:
#              self.vertical_offset = 0
#          else:
#              self.vertical_offset = (height % self.line_size) / 2
#
#          self.squares = [(x+1, y+1) for x in range(columns) for y in range(self.lines)]
#
#          attribute_dict = {
#              "width": self.width,
#              "height": self.height,
#              "spacing": self.spacing,
#              "columns": self.columns,
#              "resolution": self.resolution,
#              "shape": self.shape,
#              "dont_interlace": self.dont_interlace,
#              "file_format": self.file_format,
#              "stroke_width": self.stroke_width,
#              "stroke_color": self.stroke_color,
#              "fill_color": self.fill_color,
#              "background_color": self.background_color,
#              "equidistant": self.equidistant,
#              "filename": self.filename,
#              "footer": self.footer,
#              "dont_center": self.dont_center,
#          }
#          self.attribute_dict = attribute_dict
#
#      def write_file(self):
#          filename = self.filename
#          shape = self.shape
#          file_format = self.file_format
#
#          if filename == "":
#              filename = create_filename(prefix=shape, extension=file_format)
#
#          self.img.save(filename=filename)
#          if os.path.isfile(filename):
#              print("Created", file_format, "file", filename)
#          else:
#              print("Error creating", filename)
#
#      def do_draw(self):
#          shape = self.shape
#
#          if shape == "square":
#              self.draw_square()
#
#          elif shape == "circle":
#              self.draw_circle()
#
#          elif shape == "dots":
#              self.draw_dots()
#
#          else:
#              raise Exception(f"Unknown `shape` '{shape}'")
#
#          self.drawing(self.img)
#
#      def draw_square(self):
#          squares = self.squares
#          spacing = self.spacing
#          square_size = self.square_size
#
#          columns = self.columns
#
#          dont_interlace = self.dont_interlace
#          equidistant = self.equidistant
#          vertical_offset = self.vertical_offset
#
#          for square_x, square_y in squares:
#
#              square_data = dict(x=square_x,
#                                 y=square_y,
#                                 spacing=spacing,
#                                 square_size=square_size)
#
#              if ((square_y % 2) == 0) and ((square_x) == columns) \
#                      and not dont_interlace:
#                  continue
#
#              square_geometry = get_square_geometry(**square_data,
#                                                    dont_interlace=dont_interlace,
#                                                    equidistant=equidistant,
#                                                    vertical_offset=vertical_offset)
#
#              self.drawing.rectangle(**square_geometry)
#
#
#      def draw_circle(self):
#          squares = self.squares
#          spacing = self.spacing
#          square_size = self.square_size
#
#          columns = self.columns
#
#          dont_interlace = self.dont_interlace
#          equidistant = self.equidistant
#          vertical_offset = self.vertical_offset
#
#          for square_x, square_y in squares:
#              square_data = dict(x=square_x,
#                                 y=square_y,
#                                 spacing=spacing,
#                                 square_size=square_size)
#
#              if ((square_y % 2) == 0) and ((square_x) == columns) \
#                      and not dont_interlace:
#                  continue
#
#
#              circle_geometry = get_circle_geometry(**square_data,
#                                             dont_interlace=dont_interlace,
#                                                    equidistant=equidistant,
#                                                    vertical_offset=vertical_offset)
#
#              if DEBUG:
#                  self.draw_debug(square_data, dont_interlace, equidistant,
#                                  vertical_offset)
#
#              self.drawing.circle(**circle_geometry) # origin, perimeter
#
#      def draw_dots(self):
#
#          drawing = self.drawing
#          width = self.width
#          height = self.height
#          stroke_width = self.stroke_width
#
#          for _ in range(self.number_of_dots):
#              random_dot(drawing, width, height, stroke_width)
#
#      def draw_debug(self, square_data, dont_interlace, equidistant,
#                     vertical_offset):
#
#          square_geometry = get_square_geometry(**square_data,
#                                                dont_interlace=dont_interlace,
#                                                equidistant=equidistant,
#                                                vertical_offset=vertical_offset)
#
#          self.drawing.rectangle(**square_geometry)
#
#      def generate_json(self):# type: ignore
#          self.attribute_json = json.dumps(self.attribute_dict)
#
#          return self.attribute_json
#
#      def generate_text(self):
#          self.attribute_text = ATTRIBUTES.format(**self.attribute_dict)
#
#          return self.attribute_text


@click.command(help="Generate drawing templates in png (for digital art)"
                    " and pdf (to be printed)",
               epilog=epilog,
               short_help="sht hlp",
               options_metavar="[options]",
               no_args_is_help=False)
@click.version_option(version=__version__)
@width_option
@height_option
@spacing_option
@columns_option
@page_option
@dpi_option
@square_option
@circle_option
@dots_option
@number_of_dots_option
@dont_interlace_option
@equidistant_option
@png_option
@pdf_option
@stroke_width_option
@stroke_color_option
@fill_color_option
@background_color_option
@filename_option
@footer_option
@dont_center_option
@json_option
def generate_template(width, height, spacing, columns, page, dpi, shape,
                      dont_interlace_flag, file_format, stroke_width, stroke_color,
                      fill_color, background_color, equidistant_flag, number_of_dots, filename,
                      footer, dont_center_flag, json_flag):
    resolution_factor = dpi / 72

    dont_interlace = bool()
    if not dont_interlace_flag:
        if shape == "square":
            dont_interlace = True
        elif shape == "circle":
            dont_interlace = False
    else:
        dont_interlace = True

    equidistant = bool()
    if not equidistant_flag:
        if shape == "square":
            equidistant = False
        elif shape == "circle":
            equidistant = True
    else:
        equidistant = True  # FIXME
        #  equidistant = False  # FIXME


    if file_format == "pdf":
        page_w, page_h = PAPERSIZE_MAP[page]  # this size is for 72dpi
        width = int(page_w * resolution_factor)
        height = int(page_h * resolution_factor)

    dtg = DrawingTemplatesGenerator(width=width,
                   height=height,
                   spacing=spacing,
                   columns=columns,
                   resolution=dpi,
                   shape=shape,
                   dont_interlace=dont_interlace,
                   equidistant=equidistant,
                   number_of_dots=number_of_dots,
                   file_format=file_format,
                   stroke_width=stroke_width,
                   stroke_color=stroke_color,
                   fill_color=fill_color,
                   background_color=background_color,
                   #  stroke_color=Color(stroke_color),
                   #  fill_color=Color(fill_color),
                   #  background_color=Color(background_color),
                   filename=filename,
                   footer=footer,
                   dont_center=dont_center_flag,
                   json_output=json_flag
                   )

    dtg.do_draw()
    dtg.write_file()
    dtg.generate_text()

    print(dtg.attribute_text)


if __name__ == "__main__":
    generate_template()
