import os

import click

from wand.image import PAPERSIZE_MAP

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
        square_dont_interlace_option,
        circle_dont_interlace_option,
        equidistant_option,
        square_equidistant_option,
        circle_equidistant_option,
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

from .options import apply_options, COMMON_OPTIONS

from .options import (
        make_dont_interlace_option,
        make_equidistant_option
        )

from . import DrawingTemplatesGenerator

DEBUG = True if os.environ.get("DEBUG") else False

def _run_template(shape, **kwargs):

    #  resolution_factor = dpi / 72
    
    #  dont_interlace = bool()
    #  if not dont_interlace_flag:
    #      if shape == "square":
    #          dont_interlace = True
    #      elif shape == "circle":
    #          dont_interlace = False
    #  else:
    #      dont_interlace = True

    #  equidistant = bool()
    #  if not equidistant_flag:
    #      if shape == "square":
    #          equidistant = False
    #      elif shape == "circle":
    #          equidistant = True
    #  else:
    #      equidistant = True  # FIXME
    #      #  equidistant = False  # FIXME


    #  if file_format == "pdf":
    #      page_w, page_h = PAPERSIZE_MAP[page]  # this size is for 72dpi
    #      width = int(page_w * resolution_factor)
    #      height = int(page_h * resolution_factor)

    dtg = DrawingTemplatesGenerator(**kwargs)
    #  dtg = DrawingTemplatesGenerator(width=width,
    #                 height=height,
    #                 spacing=spacing,
    #                 columns=columns,
    #                 resolution=dpi,
    #                 shape=shape,
    #                 dont_interlace=dont_interlace,
    #                 equidistant=equidistant,
    #                 number_of_dots=number_of_dots,
    #                 file_format=file_format,
    #                 stroke_width=stroke_width,
    #                 stroke_color=stroke_color,
    #                 fill_color=fill_color,
    #                 background_color=background_color,
    #                 #  stroke_color=Color(stroke_color),
    #                 #  fill_color=Color(fill_color),
    #                 #  background_color=Color(background_color),
    #                 filename=filename,
    #                 footer=footer,
    #                 dont_center=dont_center_flag,
    #                 json_output=json_flag
    #                 )

    dtg.do_draw()

    #  if not filename:
    #      filename = dtg.generate_filename()
    #  result = dtg.write_file(filename=filename)
    filename = dtg.generate_filename()
    result = dtg.write_file(filename=filename)

    dtg.generate_text()

    if result:
        print(f"Created file `{dtg.filename}`.")

    print(dtg.attribute_text)

@click.group (help="Generate drawing templates in png (for digital art)"
                    " and pdf (to be printed)",
              epilog=epilog)
def generate_template():
    pass

@generate_template.command("square")
@make_dont_interlace_option("square")
@make_equidistant_option("square")
#  @apply_options(COMMON_OPTIONS)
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
@square_dont_interlace_option
@square_equidistant_option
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
def square_cmd(**kwargs):
    _run_template(shape="square", **kwargs)

@generate_template.command("circle")
#  @apply_options(COMMON_OPTIONS)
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
@circle_dont_interlace_option
@circle_equidistant_option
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
#  @make_dont_interlace_option("circle")
#  @make_equidistant_option("circle")
def circle_cmd(**kwargs):
    _run_template(shape="circle", **kwargs)

@generate_template.command("dots")
#  @apply_options(COMMON_OPTIONS)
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
@circle_dont_interlace_option
@circle_equidistant_option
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
@number_of_dots_option
def dots_cmd(**kwargs):
    _run_template(shape="dots", **kwargs)

#  @click.command(help="Generate drawing templates in png (for digital art)"
#                      " and pdf (to be printed)",
#                 epilog=epilog,
#                 short_help="sht hlp",
#                 options_metavar="[options]",
#                 no_args_is_help=False)
#  @click.version_option(version=__version__)
#  @width_option
#  @height_option
#  @spacing_option
#  @columns_option
#  @page_option
#  @dpi_option
#  @square_option
#  @circle_option
#  @dots_option
#  @number_of_dots_option
#  @dont_interlace_option
#  @equidistant_option
#  @png_option
#  @pdf_option
#  @stroke_width_option
#  @stroke_color_option
#  @fill_color_option
#  @background_color_option
#  @filename_option
#  @footer_option
#  @dont_center_option
#  @json_option
#  def generate_template(width, height, spacing, columns, page, dpi, shape,
#                        dont_interlace_flag, file_format, stroke_width, stroke_color,
#                        fill_color, background_color, equidistant_flag, number_of_dots, filename,
#                        footer, dont_center_flag, json_flag):
#      resolution_factor = dpi / 72
#
#      dont_interlace = bool()
#      if not dont_interlace_flag:
#          if shape == "square":
#              dont_interlace = True
#          elif shape == "circle":
#              dont_interlace = False
#      else:
#          dont_interlace = True
#
#      equidistant = bool()
#      if not equidistant_flag:
#          if shape == "square":
#              equidistant = False
#          elif shape == "circle":
#              equidistant = True
#      else:
#          equidistant = True  # FIXME
#          #  equidistant = False  # FIXME
#
#
#      if file_format == "pdf":
#          page_w, page_h = PAPERSIZE_MAP[page]  # this size is for 72dpi
#          width = int(page_w * resolution_factor)
#          height = int(page_h * resolution_factor)
#
#      dtg = DrawingTemplatesGenerator(width=width,
#                     height=height,
#                     spacing=spacing,
#                     columns=columns,
#                     resolution=dpi,
#                     shape=shape,
#                     dont_interlace=dont_interlace,
#                     equidistant=equidistant,
#                     number_of_dots=number_of_dots,
#                     file_format=file_format,
#                     stroke_width=stroke_width,
#                     stroke_color=stroke_color,
#                     fill_color=fill_color,
#                     background_color=background_color,
#                     #  stroke_color=Color(stroke_color),
#                     #  fill_color=Color(fill_color),
#                     #  background_color=Color(background_color),
#                     filename=filename,
#                     footer=footer,
#                     dont_center=dont_center_flag,
#                     json_output=json_flag
#                     )
#
#      dtg.do_draw()
#
#      if not filename:
#          filename = dtg.generate_filename()
#      result = dtg.write_file(filename=filename)
#
#      dtg.generate_text()
#
#      if result:
#          print(f"Created file `{dtg.filename}`.")
#
#      print(dtg.attribute_text)
#

if __name__ == "__main__":
    generate_template()
