import click

from wand.image import PAPERSIZE_MAP

from .defaults import attribute_dict

from .defaults import (
    DEFAULT_WIDTH,
    DEFAULT_HEIGHT,
    DEFAULT_SPACING,
    DEFAULT_COLUMNS,
    DEFAULT_PAGE,
    DEFAULT_RESOLUTION,
    DEFAULT_SHAPE,
    DEFAULT_DONT_INTERLACE,
    DEFAULT_NUMBER_OF_DOTS,
    DEFAULT_FILE_FORMAT,
    DEFAULT_STROKE_WIDTH,
    DEFAULT_STROKE_COLOR,
    DEFAULT_FILL_COLOR,
    DEFAULT_BACKGROUND_COLOR,
    DEFAULT_EQUIDISTANT,
    DEFAULT_FILENAME,
    DEFAULT_FOOTER,
    DEFAULT_DONT_CENTER,
    DEFAULT_JSON,
)


#  WIDTH = 1200
#  HEIGHT = 2000
#  SPACING = 11
#  COLUMNS = 6
#  PAGE = "a4"
#  RESOLUTION = 288
#  SHAPE = "square"
#  DONT_INTERLACE = False
#  NUMBER_OF_DOTS = 6
#  FILE_FORMAT = "png"
#  STROKE_WIDTH = 2
#  STROKE_COLOR = "black"
#  FILL_COLOR = "white"
#  BACKGROUND_COLOR = "white"
#  EQUIDISTANT = True
#  FILENAME = ""
#  FOOTER = ""
#  DONT_CENTER = False
#  JSON = False

width_option = click.option("--width",
                            type=int,
                            default=DEFAULT_WIDTH,
                            metavar="<width>",
                            show_default=True,
                            help="Width for the generated png image")

height_option = click.option("--height",
                             type=int,
                             default=DEFAULT_HEIGHT,
                             metavar="<height>",
                             show_default=True,
                             help="Height for the generated png image")

spacing_option = click.option("--spacing",
                              type=int,
                              default=DEFAULT_SPACING,
                              metavar="<spacing>",
                              show_default=True,
                              help="Margin/padding between the shapes, "
                                   "in pixels")

columns_option = click.option("--columns",
                              type=int,
                              default=DEFAULT_COLUMNS,
                              metavar="<num_of_cols>",
                              show_default=True,
                              help="How many shapes to draw in a line")

page_option = click.option("--page",
                           type=str,
                           default=DEFAULT_PAGE,
                           metavar="<page_type>",
                           show_default=True,
                           help="Page format for pdf "
                                "(see below)")  # "a4" etc... type is Choice

dpi_option = click.option("--dpi",
                          type=int,
                          default=DEFAULT_RESOLUTION,
                          metavar="<resolution>",
                          show_default=True,
                          help="Resolution for the pdf "
                               "document")  # 72, 288 etc

square_option = click.option("--square",
                             "shape",
                             is_flag=True,
                             flag_value="square",
                             default=DEFAULT_SHAPE,
                             show_default=True,
                             help="[shape] Use squares as shape")

dont_interlace_option = click.option("--dont-interlace", "dont_interlace_flag",
                             is_flag=True,
                             flag_value=True,
                             default=DEFAULT_DONT_INTERLACE,
                             show_default=True,
                             help="[--circle only] Don't interlace when using "
                                  "circles as shape; align all lines instead")

equidistant_option = click.option("--equidistant", "equidistant_flag",
                             is_flag=True,
                             flag_value=True,
                             #  flag_value=True,
                             default=DEFAULT_EQUIDISTANT,
                             show_default=True,
                             help="[--circle only] Make circles' origins "
                                  "equidistant with the line below.")
#  equidistant_option = click.option("--equidistant", "equidistant_flag",
#                               type=click.Choice(BoolAuto, case_sensitive=False),
#                               is_flag=True,
#                               flag_value=BoolAuto.TRUE,
#                               #  flag_value=True,
#                               default=BoolAuto.AUTO,
#                               show_default=False,
#                               help="[--circle only] Make circles' origins "
#                                    "equidistant with the line below.")
#
circle_option = click.option("--circle",
                             "shape",
                             is_flag=True,
                             flag_value="circle",
                             show_default=True,
                             help="[shape] Use circles as shape")

dots_option = click.option("--dots",
                             "shape",
                             is_flag=True,
                             flag_value="dots",
                             show_default=True,
                             help="[shape] Use random dots as shape")

number_of_dots_option = click.option("--number-of-dots",
                              type=int,
                              default=DEFAULT_NUMBER_OF_DOTS,
                              metavar="<number_of_dots>",
                              show_default=True,
                              help="[--dots only] How many random dots to draw")

png_option = click.option("--png",
                          "file_format",
                          is_flag=True,
                          flag_value="png",
                          default=DEFAULT_FILE_FORMAT,
                          show_default=True,
                          help="[format] Generates a png image "
                               "(for digital art)")

pdf_option = click.option("--pdf",
                          "file_format",
                          is_flag=True,
                          flag_value="pdf",
                          show_default=True,
                          help="[format] Generates a pdf document, "
                               "useful for printing")

fill_color_option = click.option("--fill-color",
                                 type=str,
                                 default=DEFAULT_FILL_COLOR,
                                 metavar="<color>",
                                 show_default=True,
                                 help="Color to fill the shapes (see below)"
                                 )

stroke_color_option = click.option("--stroke-color",
                                   type=str,
                                   default=DEFAULT_STROKE_COLOR,
                                   metavar="<color>",
                                   show_default=True,
                                   help="Color of the shapes' outline "
                                        "(see below)")

background_color_option = click.option("--background-color",
                                       type=str,
                                       default=DEFAULT_BACKGROUND_COLOR,
                                       metavar="<color>",
                                       show_default=True,
                                       help="Background color of the page "
                                       "(see below)")

stroke_width_option = click.option("--stroke-width",
                                   type=int,
                                   default=DEFAULT_STROKE_WIDTH,
                                   metavar="<width>",
                                   show_default=True,
                                   help="Width of the shapes' outline")

filename_option = click.option("--filename",
                              type=str,
                              default=DEFAULT_FILENAME,
                              metavar="<filename>",
                              show_default=False,
                              help="Choose a filename different from the "
                                   "default one.")

footer_option = click.option("--footer",
                             is_flag=True,
                             flag_value=True,
                             show_default=True,
                             default=DEFAULT_FOOTER,
                             help="Show footer")

dont_center_option = click.option("--dont-center", "dont_center_flag",
                                  is_flag=True,
                                  flag_value=True,
                                  default=DEFAULT_DONT_CENTER,
                                  show_default=True,
                                  help="Don't center the content vertically "
                                       "(align the content to top, leaving the "
                                       "whitespace below)")

json_option = click.option("--json", "json_flag",
                             is_flag=True,
                             flag_value=True,
                             default=DEFAULT_JSON,
                             show_default=True,
                             help="Output parameters as json")


epilog = f"""\
Generates a template given the options.

'page' can be any of:

{', '.join(PAPERSIZE_MAP.keys())}

'stroke-color', 'fill-color' and 'background-color' can be hexadecimal \
"#xxxxxx"
values or ImageMagick Color Names; these are described at:

https://imagemagick.org/script/color.php

<https://github.com/iacchus/drawing-templates-generator>
"""

#  width_option = click.option("--width",
#                              type=int,
#                              default=1200,
#                              metavar="<width>",
#                              show_default=True,
#                              help="Width for the generated png image")
#
#  height_option = click.option("--height",
#                               type=int,
#                               default=2000,
#                               metavar="<height>",
#                               show_default=True,
#                               help="Height for the generated png image")
#
#  spacing_option = click.option("--spacing",
#                                type=int,
#                                default=11,
#                                metavar="<spacing>",
#                                show_default=True,
#                                help="Margin/padding between the shapes, "
#                                     "in pixels")
#
#  columns_option = click.option("--columns",
#                                type=int,
#                                default=6,
#                                metavar="<num_of_cols>",
#                                show_default=True,
#                                help="How many shapes to draw in a line")
#
#  page_option = click.option("--page",
#                             type=str,
#                             default="a4",
#                             metavar="<page_type>",
#                             show_default=True,
#                             help="Page format for pdf "
#                                  "(see below)")  # "a4" etc... type is Choice
#
#  dpi_option = click.option("--dpi",
#                            type=int,
#                            default=288,
#                            metavar="<resolution>",
#                            show_default=True,
#                            help="Resolution for the pdf "
#                                 "document")  # 72, 288 etc
#
#  square_option = click.option("--square",
#                               "shape",
#                               is_flag=True,
#                               flag_value="square",
#                               default="square",
#                               show_default=True,
#                               help="[shape] Use squares as shape")
#
#  dont_interlace_option = click.option("--dont-interlace", "dont_interlace_flag",
#                               is_flag=True,
#                               flag_value=True,
#                               default=False,
#                               show_default=False,
#                               help="[--circle only] Don't interlace when using "
#                                    "circles as shape; align all lines instead")
#
#  equidistant_option = click.option("--equidistant", "equidistant_flag",
#                               is_flag=True,
#                               flag_value=True,
#                               #  flag_value=True,
#                               default=False,
#                               show_default=False,
#                               help="[--circle only] Make circles' origins "
#                                    "equidistant with the line below.")
#  #  equidistant_option = click.option("--equidistant", "equidistant_flag",
#  #                               type=click.Choice(BoolAuto, case_sensitive=False),
#  #                               is_flag=True,
#  #                               flag_value=BoolAuto.TRUE,
#  #                               #  flag_value=True,
#  #                               default=BoolAuto.AUTO,
#  #                               show_default=False,
#  #                               help="[--circle only] Make circles' origins "
#  #                                    "equidistant with the line below.")
#  #
#  circle_option = click.option("--circle",
#                               "shape",
#                               is_flag=True,
#                               flag_value="circle",
#                               show_default=True,
#                               help="[shape] Use circles as shape")
#
#  dots_option = click.option("--dots",
#                               "shape",
#                               is_flag=True,
#                               flag_value="dots",
#                               show_default=True,
#                               help="[shape] Use random dots as shape")
#
#  number_of_dots_option = click.option("--number-of-dots",
#                                type=int,
#                                default=6,
#                                metavar="<number_of_dots>",
#                                show_default=True,
#                                help="[--dots only] How many random dots to draw")
#
#  png_option = click.option("--png",
#                            "file_format",
#                            is_flag=True,
#                            flag_value="png",
#                            default="png",
#                            show_default=True,
#                            help="[format] Generates a png image "
#                                 "(for digital art)")
#
#  pdf_option = click.option("--pdf",
#                            "file_format",
#                            is_flag=True,
#                            flag_value="pdf",
#                            show_default=True,
#                            help="[format] Generates a pdf document, "
#                                 "useful for printing")
#
#  fill_color_option = click.option("--fill-color",
#                                   type=str,
#                                   default="white",
#                                   metavar="<color>",
#                                   show_default=True,
#                                   help="Color to fill the shapes (see below)"
#                                   )
#
#  stroke_color_option = click.option("--stroke-color",
#                                     type=str,
#                                     default="black",
#                                     metavar="<color>",
#                                     show_default=True,
#                                     help="Color of the shapes' outline "
#                                          "(see below)")
#
#  background_color_option = click.option("--background-color",
#                                         type=str,
#                                         default="white",
#                                         metavar="<color>",
#                                         show_default=True,
#                                         help="Background color of the page "
#                                         "(see below)")
#
#  stroke_width_option = click.option("--stroke-width",
#                                     type=int,
#                                     default=2,
#                                     metavar="<width>",
#                                     show_default=True,
#                                     help="Width of the shapes' outline")
#
#  filename_option = click.option("--filename",
#                                type=str,
#                                default="",
#                                metavar="<filename>",
#                                show_default=False,
#                                help="Choose a filename different from the "
#                                     "default one.")
#
#  footer_option = click.option("--footer",
#                               is_flag=True,
#                               flag_value=True,
#                               show_default=True,
#                               default=False,
#                               help="Show footer")
#
#  dont_center_option = click.option("--dont-center", "dont_center_flag",
#                                    is_flag=True,
#                                    flag_value=True,
#                                    default=False,
#                                    show_default=True,
#                                    help="Don't center the content vertically "
#                                         "(align the content to top, leaving the "
#                                         "whitespace below)")
#
#  json_option = click.option("--json", "json_flag",
#                               is_flag=True,
#                               flag_value=True,
#                               default=False,
#                               show_default=True,
#                               help="Output parameters as json")
#
#
#  epilog = f"""\
#  Generates a template given the options.
#
#  'page' can be any of:
#
#  {', '.join(PAPERSIZE_MAP.keys())}
#
#  'stroke-color', 'fill-color' and 'background-color' can be hexadecimal \
#  "#xxxxxx"
#  values or ImageMagick Color Names; these are described at:
#
#  https://imagemagick.org/script/color.php
#
#  <https://github.com/iacchus/drawing-templates-generator>
#  """
#
