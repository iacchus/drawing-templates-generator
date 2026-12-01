import os

import click

#  from wand.image import PAPERSIZE_MAP

from ._version import __version__

from .options import (
        width_option,
        height_option,
        spacing_option,
        columns_option,
        page_option,
        dpi_option,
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
        main_epilog,
        epilog,
        )


from . import DrawingTemplatesGenerator

DEBUG = True if os.environ.get("DEBUG") else False


def _run_template(shape, **kwargs):
    print(f"from cli: {kwargs}")

    dtg = DrawingTemplatesGenerator(shape=shape, **kwargs)

    dtg.do_draw()

    filename = kwargs.get("filename", "")
    if not filename:
        filename = dtg.generate_filename()

    result = dtg.write_file(filename=filename)

    dtg.generate_text()

    if result:
        print(f"Created file `{dtg.filename}`.")

    print(dtg.attribute_text)


@click.group (help="Generate drawing templates in png (for digital art)"
                   " and pdf (to be printed)", epilog=main_epilog)
def generate_template():
    pass


@generate_template.command("square", epilog=epilog)
@width_option
@height_option
@spacing_option
@columns_option
@page_option
@dpi_option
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


@generate_template.command("circle", epilog=epilog)
@width_option
@height_option
@spacing_option
@columns_option
@page_option
@dpi_option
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
def circle_cmd(**kwargs):
    _run_template(shape="circle", **kwargs)


@generate_template.command("dots", epilog=epilog)
@width_option
@height_option
@spacing_option
@columns_option
@page_option
@dpi_option
@number_of_dots_option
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
def dots_cmd(**kwargs):
    _run_template(shape="dots", **kwargs)


if __name__ == "__main__":
    generate_template()
