
import glob
import json
import math
import os
import random

#  from wand.image import Image
#  from wand.drawing import Drawing
#  from wand.color import Color

#  DEBUG = True if os.environ.get("DEBUG") else False

ATTRIBUTES = """
Width: {width}
Height: {height}
Spacing: {spacing}
Columns: {columns}
Resolution: {resolution}
Shape: {shape}
Don't Interlace: {dont_interlace}
File Format: {file_format}
Stroke Width: {stroke_width}
Stroke Color: {stroke_color}
Fill Color: {fill_color}
Background Color: {background_color}
Equidistant: {equidistant}
Filename: {filename}
Footer: {footer}
Don't Center (vertically): {dont_center}
"""


def get_filename_number(filename):
    filename_without_extension = filename.split(".")[0]
    number = filename_without_extension.split("-")[1]

    return number if number.isdecimal() else -1


def create_filename(prefix, extension):

    filename_wildcard = f"{prefix}-*.{extension}"
    files = glob.glob(filename_wildcard)
    numbers = [int(get_filename_number(filename)) for filename in files]
    next_number = 0
    if numbers:
        next_number = max(numbers) + 1
    next_number_str = str(next_number).zfill(3)
    filename = f"{prefix}-{next_number_str}.{extension}"

    return filename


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
#                          equidistant, vertical_offset):
#      line_size = get_line_size(square_size=square_size, spacing=spacing,
#                                equidistant=equidistant)
#
#      interlacing_offset = (square_size/2) if (y % 2 == 0) \
#                                              and not dont_interlace else 0
#      left = spacing * x + (x-1)*square_size + interlacing_offset
#      if equidistant:
#          top = spacing + (y-1)*line_size
#          #  top = spacing + (y-1)*line_size + 4  # FIXME: this +4
#      else:
#          top = spacing * y + (y-1)*square_size
#
#      #  origin_x = left + (square_size/2)
#      #  origin_y = top + (square_size/2)
#      origin_x = left + (square_size/2)
#      origin_y = top + (square_size/2) + (vertical_offset) - spacing
#
#      #  perimeter_x = left + (square_size/2)
#      #  perimeter_y = top
#      perimeter_x = left + (square_size/2)
#      #  perimeter_x = left + (square_size/2) + (vertical_offset)
#      perimeter_y = top + (vertical_offset) - spacing
#      #  perimeter_y = top
#
#      #  perimeter_y = top + vertical_offset
#
#      geometry = dict(
#              origin=(origin_x, origin_y),
#              perimeter=(perimeter_x, perimeter_y)
#              )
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


