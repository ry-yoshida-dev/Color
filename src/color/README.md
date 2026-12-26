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
| [palette/](./palette/README.md) | `CategoricalPalette` and its curated presets |
| [contrast/](./contrast/README.md) | WCAG luminance and contrast, and readable text color choice |
| [configs/](./configs/README.md) | Plain-value configurations of palettes and text colors for YAML and Hydra |
| [id2color.py](./id2color.py) | `ID2IntColor`: a random or palette color per identifier |
| [ratio2colors.py](./ratio2colors.py) | `Ratio2IntColor`: a color bin for a ratio in [0, 1] |
| [types.py](./types.py) | Type aliases for raw color values |
| [py.typed](./py.typed) | Marker declaring the package as typed for static analysers |

## Examples

The default bins of `Ratio2IntColor`, from 0.0 on the left to 1.0 on the right:

![Ratio2IntColor bins](img/color.png)
