## drawing-templates-generator

### Features

* Three modes: `square`, `circle` and `dots`.
* Generates a template with squares or circles (for Loomis' style heads).
* Generates a sheet with random dots for risk practicing.
* Generates PNG, for digital art.
* Generates PDF, for printing the template.
* PDF paper size can be changed via a set of predefined sizes.
* Colors can be changed (fill, outline and background).
* Template's margin/padding can be changed.

### More examples

For fore examples, check our [wiki](https://github.com/iacchus/drawing-templates-generator/wiki)

### Dependencies

* python 3 with pip
* [imagemagick-dev](https://docs.wand-py.org/en/0.7.3/#wand)

#### Debian, Ubuntu etc

```
sudo apt-get install python3 python3-pip libmagickwand-dev
```

#### Archlinux

```
sudo pacman -Syu python imagemagick
```

### Installing

```
pip install drawing-templates-generator
```

### WAT

here are some examples

```sh
drawing-templates-generato square --columns 6
```

![](https://github.com/iacchus/drawing-templates-generator/blob/main/res/square-000.png?raw=true)

---

```sh
drawing-templates-generator circle --columns 8
```

![](https://github.com/iacchus/drawing-templates-generator/blob/main/res/circle-000.png?raw=true)

---

```sh
drawing-templates-generator circle --columns 6 --dont-interlace --spacing 33 --no-equidistant
```

![](https://github.com/iacchus/drawing-templates-generator/blob/main/res/circle-001.png?raw=true)

---

```sh
drawing-templates-generator square --columns 7 --spacing=0 --stroke-width 1 --stroke-color "#000000"
```

![](https://github.com/iacchus/drawing-templates-generator/blob/main/res/square-001.png?raw=true)

---

```sh
drawing-templates-generator dots --number-of-dots 12 --stroke-width 3
```

![](https://github.com/iacchus/drawing-templates-generator/blob/main/res/dots-000.png?raw=true)

---

### Usage

```sh
drawing-templates-generator --help
```

```
Usage: drawing-templates-generator [OPTIONS] COMMAND [ARGS]...

  Generate drawing templates in png (for digital art) and pdf (to be printed)

Options:
  --version  Show the version and exit.
  --help     Show this message and exit.

Commands:
  circle
  dots
  square

  <https://github.com/iacchus/drawing-templates-generator>
```

#### `square` command

```sh
drawing-templates-generator square --help
```

```
Usage: drawing-templates-generator square [OPTIONS]

Options:
  --width <width>                 Width for the generated png image
  --height <height>               Height for the generated png image
  --spacing <spacing>             Margin/padding between the shapes, in pixels
  --columns <num_of_cols>         How many shapes to draw in a line
  --page <page_type>              Page format for pdf (see below)
  --dpi <dpi_resolution>          Resolution for the PDF document
  --dont-interlace / --interlace  Don't interlace when using circles as shape;
                                  align all lines instead
  --equidistant / --no-equidistant
                                  Make circles' origins equidistant with the
                                  line below.
  -f, --format [png|pdf]          Output format. Values are ('png', 'pdf')
                                  [default: png]
  --stroke-width <width>          Width of the shapes' outline
  --stroke-color <color>          Color of the shapes' outline (see below)
  --fill-color <color>            Color to fill the shapes (see below)
  --background-color <color>      Background color of the page (see below)
  --filename <filename>           Choose a filename different from the default
                                  one.
  --footer                        Show footer
  --dont-center / --center        Don't center the content vertically (align
                                  the content to top, leaving the whitespace
                                  below)
  --json-output / --no-json-output
                                  Output parameters as JSON
  --help                          Show this message and exit.

  Generates a template given the options.

  'page' can be any of:

  4x6, 5x7, 7x9, 8x10, 9x11, 9x12, 10x13, 10x14, 11x17, 4A0, 2A0, a0, a1, a2,
  a3, a4, a4small, a5, a6, a7, a8, a9, a10, archa, archb, archC, archd, arche,
  b0, b1, b10, b2, b3, b4, b5, b6, b7, b8, b9, c0, c1, c2, c3, c4, c5, c6, c7,
  csheet, dsheet, esheet, executive, flsa, flse, folio, halfletter, isob0,
  isob1, isob10, isob2, isob3, isob4, isob5, isob6, isob7, isob8, isob9,
  jisb0, jisb1, jisb2, jisb3, jisb4, jisb5, jisb6, ledger, legal, letter,
  lettersmall, monarch, quarto, statement, tabloid

  'stroke-color', 'fill-color' and 'background-color' can be hexadecimal
  "#xxxxxx" values or ImageMagick Color Names; these are described at:

  https://imagemagick.org/script/color.php

  <https://github.com/iacchus/drawing-templates-generator>
```

#### `circle` command

```sh
drawing-templates-generator dots --help
```

```
Usage: drawing-templates-generator circle [OPTIONS]

Options:
  --width <width>                 Width for the generated png image
  --height <height>               Height for the generated png image
  --spacing <spacing>             Margin/padding between the shapes, in pixels
  --columns <num_of_cols>         How many shapes to draw in a line
  --page <page_type>              Page format for pdf (see below)
  --dpi <dpi_resolution>          Resolution for the PDF document
  --dont-interlace / --interlace  Don't interlace when using circles as shape;
                                  align all lines instead
  --equidistant / --no-equidistant
                                  Make circles' origins equidistant with the
                                  line below.
  -f, --format [png|pdf]          Output format. Values are ('png', 'pdf')
                                  [default: png]
  --stroke-width <width>          Width of the shapes' outline
  --stroke-color <color>          Color of the shapes' outline (see below)
  --fill-color <color>            Color to fill the shapes (see below)
  --background-color <color>      Background color of the page (see below)
  --filename <filename>           Choose a filename different from the default
                                  one.
  --footer                        Show footer
  --dont-center / --center        Don't center the content vertically (align
                                  the content to top, leaving the whitespace
                                  below)
  --json-output / --no-json-output
                                  Output parameters as JSON
  --help                          Show this message and exit.

  Generates a template given the options.

  'page' can be any of:

  4x6, 5x7, 7x9, 8x10, 9x11, 9x12, 10x13, 10x14, 11x17, 4A0, 2A0, a0, a1, a2,
  a3, a4, a4small, a5, a6, a7, a8, a9, a10, archa, archb, archC, archd, arche,
  b0, b1, b10, b2, b3, b4, b5, b6, b7, b8, b9, c0, c1, c2, c3, c4, c5, c6, c7,
  csheet, dsheet, esheet, executive, flsa, flse, folio, halfletter, isob0,
  isob1, isob10, isob2, isob3, isob4, isob5, isob6, isob7, isob8, isob9,
  jisb0, jisb1, jisb2, jisb3, jisb4, jisb5, jisb6, ledger, legal, letter,
  lettersmall, monarch, quarto, statement, tabloid

  'stroke-color', 'fill-color' and 'background-color' can be hexadecimal
  "#xxxxxx" values or ImageMagick Color Names; these are described at:

  https://imagemagick.org/script/color.php

  <https://github.com/iacchus/drawing-templates-generator>
```

#### `dots` command

```sh
drawing-templates-generator dots --help
```

```
Usage: drawing-templates-generator dots [OPTIONS]

Options:
  --width <width>                 Width for the generated png image
  --height <height>               Height for the generated png image
  --spacing <spacing>             Margin/padding between the shapes, in pixels
  --columns <num_of_cols>         How many shapes to draw in a line
  --page <page_type>              Page format for pdf (see below)
  --dpi <dpi_resolution>          Resolution for the PDF document
  --number-of-dots <number_of_dots>
                                  [`dots` only] How many random dots to draw
  -f, --format [png|pdf]          Output format. Values are ('png', 'pdf')
                                  [default: png]
  --stroke-width <width>          Width of the shapes' outline
  --stroke-color <color>          Color of the shapes' outline (see below)
  --fill-color <color>            Color to fill the shapes (see below)
  --background-color <color>      Background color of the page (see below)
  --filename <filename>           Choose a filename different from the default
                                  one.
  --footer                        Show footer
  --json-output / --no-json-output
                                  Output parameters as JSON
  --help                          Show this message and exit.

  Generates a template given the options.

  'page' can be any of:

  4x6, 5x7, 7x9, 8x10, 9x11, 9x12, 10x13, 10x14, 11x17, 4A0, 2A0, a0, a1, a2,
  a3, a4, a4small, a5, a6, a7, a8, a9, a10, archa, archb, archC, archd, arche,
  b0, b1, b10, b2, b3, b4, b5, b6, b7, b8, b9, c0, c1, c2, c3, c4, c5, c6, c7,
  csheet, dsheet, esheet, executive, flsa, flse, folio, halfletter, isob0,
  isob1, isob10, isob2, isob3, isob4, isob5, isob6, isob7, isob8, isob9,
  jisb0, jisb1, jisb2, jisb3, jisb4, jisb5, jisb6, ledger, legal, letter,
  lettersmall, monarch, quarto, statement, tabloid

  'stroke-color', 'fill-color' and 'background-color' can be hexadecimal
  "#xxxxxx" values or ImageMagick Color Names; these are described at:

  https://imagemagick.org/script/color.php

  <https://github.com/iacchus/drawing-templates-generator>
```


### Interactive use

#### As a Jupyter Notebook

![](https://private-user-images.githubusercontent.com/881531/725083364-c956dece-dfb8-49d8-b09a-2d5e64aadfe6.png?jwt=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJnaXRodWIuY29tIiwiYXVkIjoicmF3LmdpdGh1YnVzZXJjb250ZW50LmNvbSIsImtleSI6ImtleTUiLCJleHAiOjE3OTYxODQxMjgsIm5iZiI6MTc5NjE4MzgyOCwicGF0aCI6Ii84ODE1MzEvNzI1MDgzMzY0LWM5NTZkZWNlLWRmYjgtNDlkOC1iMDlhLTJkNWU2NGFhZGZlNi5wbmc_WC1BbXotQWxnb3JpdGhtPUFXUzQtSE1BQy1TSEEyNTYmWC1BbXotQ3JlZGVudGlhbD1BS0lBVkNPRFlMU0E1M1BRSzRaQSUyRjIwMjYxMjAyJTJGdXMtZWFzdC0xJTJGczMlMkZhd3M0X3JlcXVlc3QmWC1BbXotRGF0ZT0yMDI2MTIwMlQwMzU3MDhaJlgtQW16LUV4cGlyZXM9MzAwJlgtQW16LVNpZ25hdHVyZT04ODhlMmQ5ZjA5YzMzMDkyYjk4NWVmMzQ1YWIxMjNjYWE0ZmVmMDNiOTJmYjJjOWEyN2Q4OWU2YmRjM2RlNjNjJlgtQW16LVNpZ25lZEhlYWRlcnM9aG9zdCZyZXNwb25zZS1jb250ZW50LXR5cGU9aW1hZ2UlMkZwbmcifQ.mVdGyS_-kkDxSeSUfby-tfun4wU44FkFXbBvSn4NkwA)

#### As a Marimo Notebook

![](https://private-user-images.githubusercontent.com/881531/725093548-e285a557-148c-4c1d-a589-e7c3eed21dc1.png?jwt=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJnaXRodWIuY29tIiwiYXVkIjoicmF3LmdpdGh1YnVzZXJjb250ZW50LmNvbSIsImtleSI6ImtleTUiLCJleHAiOjE3OTYxODQzODgsIm5iZiI6MTc5NjE4NDA4OCwicGF0aCI6Ii84ODE1MzEvNzI1MDkzNTQ4LWUyODVhNTU3LTE0OGMtNGMxZC1hNTg5LWU3YzNlZWQyMWRjMS5wbmc_WC1BbXotQWxnb3JpdGhtPUFXUzQtSE1BQy1TSEEyNTYmWC1BbXotQ3JlZGVudGlhbD1BS0lBVkNPRFlMU0E1M1BRSzRaQSUyRjIwMjYxMjAyJTJGdXMtZWFzdC0xJTJGczMlMkZhd3M0X3JlcXVlc3QmWC1BbXotRGF0ZT0yMDI2MTIwMlQwNDAxMjhaJlgtQW16LUV4cGlyZXM9MzAwJlgtQW16LVNpZ25hdHVyZT05YzMzNTNmNDAxYzQ4NDA0ZTYzMmE4NzU2N2EzMjM0NTJmYmQ5NzRhYzI0NWU4NTU5MzlkNzNkMjM0YWU1NDRiJlgtQW16LVNpZ25lZEhlYWRlcnM9aG9zdCZyZXNwb25zZS1jb250ZW50LXR5cGU9aW1hZ2UlMkZwbmcifQ.9rtwFNxnY5erB8DXVkrGZlx1VTmpYcxCC30mxeb8Jaw)
