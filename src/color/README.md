# color

## Overview

Color representations, conversions between them, and color assignment. Public names are re-exported from
[`__init__.py`](./__init__.py).

## Components

| Component | Description |
| --------- | ----------- |
| [container/](./container/README.md) | `ColorContainer` and its validated, immutable color values |
| [color_format.py](./color_format.py) | `ColorFormat`: infers the format of a raw value and maps it to its container |
| [color_converter.py](./color_converter.py) | `ColorConverter`: conversions between plain RGB, BGR, grayscale, and hex values |
| [palette/](./palette/README.md) | `CategoricalPalette`, buildable from YAML, and its curated presets |
| [contrast/](./contrast/README.md) | WCAG luminance and contrast, and readable text color choice |
| [id_assigner.py](./id_assigner.py) | `IdColorAssigner`: a random color per identifier |
| [ratio_mapper.py](./ratio_mapper.py) | `RatioColorMapper`: a color bin for a ratio in [0, 1] |
| [types.py](./types.py) | Type aliases for raw color values |
| [py.typed](./py.typed) | Marker declaring the package as typed for static analysers |

## Examples

The default bins of `RatioColorMapper`, from 0.0 on the left to 1.0 on the right:

![RatioColorMapper bins](img/color.png)
