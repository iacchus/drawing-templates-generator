
import math
import random

#  from . import DEBUG

from .misc import is_pair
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
                        line_size, equidistant, vertical_offset):
    #  line_size = get_line_size(square_size=square_size, spacing=spacing,
                              #  equidistant=equidistant)

    interlace = not dont_interlace

    if is_pair(y) and interlace:
        interlacing_offset = square_size / 2
    else:
        interlacing_offset = 0  # dont_interlace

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

    if vertical_offset:
        resulting_offset = vertical_offset - (spacing/2)
        resulting_offset = vertical_offset - (spacing)
    else:
        #  resulting_offset = spacing
        resulting_offset = 0

    geometry = dict(
            left=left,
            top=top + resulting_offset,
            right=right,
            bottom=bottom + resulting_offset
            )

    return geometry

def get_circle_geometry2(x, y, spacing, square_size, dont_interlace,
                        line_size, equidistant, vertical_offset):
    #  line_size = get_line_size(square_size=square_size, spacing=spacing,
    #                            equidistant=equidistant)

    square_geometry = get_square_geometry(x=x, y=y, spacing=spacing,
                                          square_size=square_size,
                                          dont_interlace=dont_interlace,
                                          line_size=line_size,
                                          equidistant=equidistant,
                                          vertical_offset=vertical_offset)

    origin_x = (square_geometry["left"] + square_geometry["right"]) / 2
    origin_y = (square_geometry["top"] + square_geometry["bottom"]) / 2

    perimeter_x = (square_geometry["left"] + square_geometry["right"]) / 2
    perimeter_y = square_geometry["top"]

    interlace = not dont_interlace

    if vertical_offset:
        resulting_offset = vertical_offset - (spacing/2)
    else:
        #  resulting_offset = spacing
        resulting_offset = 0

    if is_pair(y) and interlace:
        interlacing_offset = square_size / 2
    else:
        interlacing_offset = 0  # dont_interlace

    left = spacing * x + (x-1) * square_size + interlacing_offset
    if equidistant:
        #  top = spacing + (y-1) * line_size + vertical_offset
        top = (y-1) * line_size + vertical_offset
        #  top = spacing + (y-1) * line_size + vertical_offset
        #  top = spacing + (y-1) * line_size + resulting_offset
        #  top = spacing * y + (y-1)*line_size + vertical_offset
    else:
        top = spacing * y + (y-1)*square_size + vertical_offset

    #  origin_x = left + (square_size/2)
    #  origin_y = top + (square_size/2) + (vertical_offset) - (line_size/2) - (spacing/2)
    #  origin_y = top + (square_size/2) + resulting_offset - (line_size/2)
    #  origin_y = top + (square_size/2) + vertical_offset# - (line_size)
    #  origin_y = top + (square_size/2) + vertical_offset - (line_size/2)

    #  perimeter_x = left + (square_size/2)
    #  perimeter_y = top + (vertical_offset) - ((line_size)/2) - (spacing/2)
    #  perimeter_y = top + resulting_offset - (line_size/2)
    #  perimeter_y = top
    #  perimeter_y = (y-1) * line_size# + vertical_offset
    #  perimeter_y = top + square_size + vertical_offset - (line_size/2)

    geometry = dict(
            origin=(origin_x, origin_y),
            perimeter=(perimeter_x, perimeter_y)
            )

    return geometry

def get_circle_geometry(x, y, spacing, square_size, dont_interlace,
                        line_size, equidistant, vertical_offset):
    #  line_size = get_line_size(square_size=square_size, spacing=spacing,
    #                            equidistant=equidistant)

    square_geometry = get_square_geometry(x=x, y=y, spacing=spacing,
                                          square_size=square_size,
                                          dont_interlace=dont_interlace,
                                          line_size=line_size,
                                          equidistant=equidistant,
                                          vertical_offset=vertical_offset)

    square_center_x = (square_geometry["left"] + square_geometry["right"]) / 2
    square_center_y = (square_geometry["top"] + square_geometry["bottom"]) / 2
    interlace = not dont_interlace

    if vertical_offset:
        resulting_offset = vertical_offset - (spacing/2)
    else:
        #  resulting_offset = spacing
        resulting_offset = 0

    if is_pair(y) and interlace:
        interlacing_offset = square_size / 2
    else:
        interlacing_offset = 0  # dont_interlace

    left = spacing * x + (x-1) * square_size + interlacing_offset
    if equidistant:
        #  top = spacing + (y-1) * line_size + vertical_offset
        top = (y-1) * line_size + vertical_offset
        #  top = spacing + (y-1) * line_size + vertical_offset
        #  top = spacing + (y-1) * line_size + resulting_offset
        #  top = spacing * y + (y-1)*line_size + vertical_offset
    else:
        top = spacing * y + (y-1)*square_size + vertical_offset

    origin_x = left + (square_size/2)
    #  origin_y = top + (square_size/2) + (vertical_offset) - (line_size/2) - (spacing/2)
    #  origin_y = top + (square_size/2) + resulting_offset - (line_size/2)
    #  origin_y = top + (square_size/2) + vertical_offset# - (line_size)
    origin_y = top + (square_size/2) + vertical_offset - (line_size/2)

    perimeter_x = left + (square_size/2)
    #  perimeter_y = top + (vertical_offset) - ((line_size)/2) - (spacing/2)
    #  perimeter_y = top + resulting_offset - (line_size/2)
    #  perimeter_y = top
    #  perimeter_y = (y-1) * line_size# + vertical_offset
    perimeter_y = top + square_size + vertical_offset - (line_size/2)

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

    geometry = dict(
            origin=(origin_x, origin_y),
            perimeter=(perimeter_x, perimeter_y)
            )

    return geometry

