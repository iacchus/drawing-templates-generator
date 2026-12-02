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
    attrs = {
        "width": 1024,
        "height": 600,
        "columns": 11,
        "spacing": 0,
        "stroke_width": 0.5,
        "background_color": "#666699",
        "fill_color": "#666699",
        "stroke_color": "#ffffffcc"  # colors support transparency
    }
    return (attrs,)


@app.cell
def _(DrawingTemplatesGenerator, attrs: dict[str, float | int | str]):
    dtg = DrawingTemplatesGenerator(shape="circle", **attrs)
    return (dtg,)


@app.cell
def _(dtg):
    dtg.do_draw()


@app.cell
def _(dtg):
    dtg.generate_png_blob()


@app.cell
def _(dtg, mo):
    mo.image(dtg.png)


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
