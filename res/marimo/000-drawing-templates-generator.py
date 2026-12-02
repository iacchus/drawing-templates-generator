import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell
def _():
    from drawing_templates_generator.app import DrawingTemplatesGenerator

    return (DrawingTemplatesGenerator,)


@app.cell
def _(DrawingTemplatesGenerator):
    dtg = DrawingTemplatesGenerator(width=300, height=300)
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


if __name__ == "__main__":
    app.run()
