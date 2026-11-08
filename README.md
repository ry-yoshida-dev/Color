# Color

## Overview

`color` converts colors between representations and assigns colors to identifiers and ratios.

| Component | Purpose |
| --- | --- |
| `ColorContainer` (`RGB_INT`, `RGB_FLOAT`, `RGBA`, `Hex`, `HSV`) | Validated, immutable color values that convert into one another |
| `ColorConverter` | Conversions between plain tuples: RGB, BGR, grayscale, and hex |
| `ID2IntColor` | A random color per identifier, stable across lookups |
| `Ratio2IntColor` | A color bin for a ratio in [0, 1], such as a confidence score |

See [src/color/README.md](src/color/README.md) for the package layout.

## Installation

```bash
pip install .
```

## Usage

```python
from color import ColorContainer, ColorConverter, ID2IntColor, Ratio2IntColor

hex_color = ColorConverter.RGB_INT2HEX((255, 128, 0))  # "#ff8000"
rgba = ColorContainer.register("#ff8000").to_rgb_int.to_rgba(alpha=128)

track_color = ID2IntColor().get_bgr_int_color("track-001")
score_color = Ratio2IntColor().get_rgb_int_color(0.72)
```
