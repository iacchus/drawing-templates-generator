import glob

from .defaults import (
        attribute_dict,
        DEFAULT_SHAPE,
        BASE_DEFAULTS,
        MODE_DEFAULT
    )

ATTRIBUTES = """
Width: {width}
Height: {height}
Spacing: {spacing}
Columns: {columns}
Page: {page}
DPI: {dpi}
Shape: {shape}
Don't Interlace: {dont_interlace}
File Format: {file_format}
Stroke Width: {stroke_width}
Stroke Color: {stroke_color}
Fill Color: {fill_color}
Background Color: {background_color}
Number of Dots: {number_of_dots}
Equidistant: {equidistant}
Filename: {filename}
Footer: {footer}
Don't Center (vertically): {dont_center}
"""

def get_filename_number(filename):
    filename_without_extension = filename.split(".")[0]
    number = filename_without_extension.split("-")[1]

    return number if number.isdecimal() else -1


def create_filename(prefix, extension):

    filename_wildcard = f"{prefix}-*.{extension}"
    files = glob.glob(filename_wildcard)
    numbers = [int(get_filename_number(filename)) for filename in files]
    next_number = 0
    if numbers:
        next_number = max(numbers) + 1
    next_number_str = str(next_number).zfill(3)
    filename = f"{prefix}-{next_number_str}.{extension}"

    return filename


def is_pair(var):
    return bool(var%2==0)


#  def get_mode_default(option, shape=DEFAULT_SHAPE):
#      """Retorna o padrão de `option` para um `shape`, caindo no padrão global."""
#      mode_cfg = MODE_DEFAULT.get(shape, {})
#      if option in mode_cfg:
#          return mode_cfg[option]
#      return attribute_dict[option]


#  def resolve_options(shape=DEFAULT_SHAPE, **overrides):
#      """Combina defaults globais, defaults do `shape` e valores explícitos (não None)."""
#      if shape not in MODE_DEFAULT:
#          raise ValueError(f"Unknown `shape`: {shape!r}")
#
#      resolved = {**attribute_dict, **MODE_DEFAULT[shape]}
#      for key, value in overrides.items():
#          if value is not None:
#              resolved[key] = value
#      return resolved

def resolve_options(shape=DEFAULT_SHAPE, **overrides):
    if shape not in MODE_DEFAULT:
        raise ValueError(f"Unknown `shape`: {shape!r}")

    unknown = set(overrides) - set(BASE_DEFAULTS)
    if unknown:
        raise TypeError(f"Unknown option(s): {', '.join(sorted(unknown))}")

    resolved = {**BASE_DEFAULTS, **MODE_DEFAULT[shape]}
    for key, value in overrides.items():
        if value is not None:
            resolved[key] = value
    return resolved
