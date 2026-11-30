
import math
#  import os
import random

#  DEBUG = True if os.environ.get("DEBUG") else False


def get_square_size(page_size, spacing, columns):
    outer_margin = spacing * 2
    intermediary_total_padding = ((columns-1) * spacing)
    spacing_total_size = outer_margin + intermediary_total_padding
    square_total_size = page_size - spacing_total_size
    square_size = square_total_size / columns

    return square_size


def get_line_size(square_size, spacing, equidistant):

    if equidistant:
        alpha_angle_degrees = 30
        cosene = math.cos(math.radians(alpha_angle_degrees))
        hypotenuse = square_size + spacing

        # cos alpha = b/c
        #  b = c * cos alpha
        line_size = hypotenuse * cosene

    else:
        line_size = square_size + spacing

    return line_size


def get_max_lines(page_height, spacing, line_size):
    page_height_without_outer_margins = page_height - (spacing*2)
    max_lines = int(page_height_without_outer_margins / line_size)  # floor

    return max_lines


def get_square_geometry(x, y, spacing, square_size, dont_interlace,
                        equidistant, vertical_offset):
    line_size = get_line_size(square_size=square_size, spacing=spacing,
                              equidistant=equidistant)

    interlacing_offset = (square_size/2) if (y % 2 == 0) \
                                            and not dont_interlace else 0
    left = spacing * x + (x-1)*square_size + interlacing_offset
    right = spacing * x + interlacing_offset + (x)*square_size  # FIXME: ioffset order

    if equidistant:
        top = spacing + (y-1)*line_size
        bottom = spacing + (y)*line_size
    else:
        if y == 1:
            top = spacing
            bottom = spacing + square_size
        else:
            top = spacing + (y-1) * line_size
            bottom = spacing + (y-1) * line_size + square_size

    geometry = dict(
            left=left,
            top=top + vertical_offset,
            #  top=top,
            right=right,
            bottom=bottom + vertical_offset
            #  bottom=bottom
            )
    #  geometry = dict(
    #          left=left,
    #          top=top + vertical_offset,
    #          right=right,
    #          bottom=bottom + vertical_offset
    #          )

    return geometry


def get_circle_geometry(x, y, spacing, square_size, dont_interlace,
                        equidistant, vertical_offset):
    line_size = get_line_size(square_size=square_size, spacing=spacing,
                              equidistant=equidistant)

    interlacing_offset = (square_size/2) if (y % 2 == 0) \
                                            and not dont_interlace else 0
    left = spacing * x + (x-1)*square_size + interlacing_offset
    if equidistant:
        #  top = spacing + (y-1)*line_size
        top = spacing + (y-1)*line_size
        #  top = spacing + (y-1)*line_size + 4  # FIXME: this +4
    else:
        top = spacing * y + (y-1)*square_size + vertical_offset/4

    #  origin_x = left + (square_size/2)
    #  origin_y = top + (square_size/2)
    origin_x = left + (square_size/2)
    #  origin_y = top + (square_size/2) + (vertical_offset) - spacing
    origin_y = top + (square_size/2) + (vertical_offset) - spacing

    #  perimeter_x = left + (square_size/2)
    #  perimeter_y = top
    perimeter_x = left + (square_size/2)
    #  perimeter_x = left + (square_size/2) + (vertical_offset)
    perimeter_y = top + (vertical_offset) - spacing
    #  perimeter_y = top

    #  perimeter_y = top + vertical_offset

    geometry = dict(
            origin=(origin_x, origin_y),
            perimeter=(perimeter_x, perimeter_y)
            )

    return geometry


def get_random_dot_geometry(width, height, stroke_width):
    x = random.randint(a=0, b=width-1)
    y = random.randint(a=0, b=height-1)

    origin_x = x
    origin_y = y
    perimeter_x = x-stroke_width/2
    perimeter_y = y

    #  drawing.circle(origin=(origin_x, origin_y), perimeter=(perimeter_x, perimeter_y))
    geometry = dict(
            origin=(origin_x, origin_y),
            perimeter=(perimeter_x, perimeter_y)
            )

    return geometry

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



