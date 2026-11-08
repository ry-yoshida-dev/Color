# container

## Overview

Immutable color values that validate their channels on construction and convert into one another through `RGB_INT`.

## Components

| Component | Description |
| --------- | ----------- |
| [base_class.py](./base_class.py) | `ColorContainer`: abstract base, and `register` to wrap a raw value in its container |
| [rgb/](./rgb/README.md) | Containers with red, green, and blue channels |
| [hex.py](./hex.py) | `Hex`: `#rrggbb` string |
| [hsv.py](./hsv.py) | `HSV`: hue, saturation, and value in 0.0-1.0 |

## Examples

```python
from color.container import HSV, Hex

hsv = HSV.from_hex(Hex(value="#00ff00"))
rgba = hsv.to_rgb_int.to_rgba(alpha=128)
```
