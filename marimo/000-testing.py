import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium", auto_download=["html"])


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
    attributes = {
        "width": 1024,
        "height":768,
        "columns": 11,
        "spacing": 0,
        "stroke_width": 0.5,
        "background_color": "#666699",
        "fill_color": "#666699",
        "stroke_color": "white"
    }
    return (attributes,)


@app.cell
def _(DrawingTemplatesGenerator, attributes: dict[str, float | int | str]):
    dtg = DrawingTemplatesGenerator(shape="circle", **attributes)
    return (dtg,)


@app.cell
def _(dtg):
    dtg.do_draw()


@app.cell
def _(dtg):
    dtg.generate_image_blob()


@app.cell
def _(dtg, mo):
    mo.image(dtg.png)


if __name__ == "__main__":
    app.run()
