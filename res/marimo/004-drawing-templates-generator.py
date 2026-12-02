import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell
def _():
    from drawing_templates_generator import DrawingTemplatesGenerator

    return (DrawingTemplatesGenerator,)


@app.cell
def _():
    DEBUG = True


@app.cell
def _():
    attrs = {
        #"spacing": 3,
        "columns": 4,
        "background_color": "black",
        "stroke_width": 1,
        "stroke_color": "white",
        "fill_color": "none",
        #"dont_interlace": True,
        #dont_interlace": False,
        #"dont_center": False,
        #"dont_center": True,
        #"equidistant": True,
        #"equidistant": False,
    }
    return (attrs,)


@app.cell
def _(DrawingTemplatesGenerator, attrs: dict[str, int | str]):
    dtg = DrawingTemplatesGenerator(width=300, height=300, shape="circle", **attrs)
    return (dtg,)


@app.cell
def _(dtg):
    dtg.do_draw()


@app.cell
def _(dtg):
    dtg.generate_image_blob()


@app.cell
def _(dtg, mo):
    mo.image(src=dtg.png)


@app.cell
def _(dtg):
    dtg.height


@app.cell
def _(dtg):
    dtg.line_size


@app.cell
def _(dtg):
    dtg.squares_coordinates


@app.cell
def _(dtg):
    dtg.circles_coordinates


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
