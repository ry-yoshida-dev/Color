# Color

## Overview

`color` converts colors between representations, assigns colors to categories, identifiers and ratios, and
measures contrast for readable text.

| Component | Purpose |
| --- | --- |
| `ColorContainer` (`RGB_INT`, `RGB_FLOAT`, `RGBA`, `Hex`, `HSV`) | Validated, immutable color values that convert into one another |
| `ColorConverter` | Conversions between plain tuples: RGB, BGR, grayscale, and hex |
| `CategoricalPalette`, `PalettePreset` | Curated palettes (vivid, bright, Okabe-Ito, Tableau 10) or custom colors mapping keys or identifiers to colors, built directly from YAML |
| `ID2IntColor` | A random or palette color per identifier, stable across lookups |
| `Ratio2IntColor` | A color bin for a ratio in [0, 1], such as a confidence score |
| `WCAGContrast`, `ReadableTextColor` | WCAG relative luminance and contrast ratios, and dark or light text per background |

See [src/color/README.md](src/color/README.md) for the package layout.

## Installation

```bash
pip install .
```

## Usage

```python
from color import ColorContainer, ColorConverter, ID2IntColor, Ratio2IntColor
from color import CategoricalPalette, PalettePreset, ReadableTextColor

hex_color = ColorConverter.RGB_INT2HEX((255, 128, 0))  # "#ff8000"
rgba = ColorContainer.register("#ff8000").to_rgb_int.to_rgba(alpha=128)

track_color = ID2IntColor().get_bgr_int_color("track-001")
score_color = Ratio2IntColor().get_rgb_int_color(0.72)

palette = CategoricalPalette.from_preset(PalettePreset.OKABE_ITO)
class_colors = palette.colors_of(class_indices)  # uint8 RGB, shape (N, 3)
# Dark text on yellow plates, white text on blue ones.
text_colors = ReadableTextColor().for_backgrounds(class_colors)
```

`CategoricalPalette` builds from a YAML or Hydra section with `DataclassInitializer`, a preset or custom colors:

```yaml
palette:
  preset: okabe_ito
# or
palette:
  colors: [{value: '#ff0000'}, {value: '#00ff00'}]
```
