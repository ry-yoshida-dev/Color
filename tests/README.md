# tests

## Overview

Pytest suite, laid out like `src/color`.

## Components

| Component | Description |
| --------- | ----------- |
| [test_color_converter.py](./test_color_converter.py) | `ColorConverter` conversions and hex validation |
| [test_color_format.py](./test_color_format.py) | `ColorFormat` inference and container mapping |
| [test_id_assigner.py](./test_id_assigner.py) | `IdColorAssigner` stability and reproducibility |
| [test_ratio_mapper.py](./test_ratio_mapper.py) | `RatioColorMapper` bins and ratio validation |
| [container/](./container/README.md) | Color containers |
| [palette/](./palette/README.md) | Categorical palettes |
| [contrast/](./contrast/README.md) | Contrast and readable text colors |
| [configs/](./configs/README.md) | Runtime classes built from dicts and YAML |

## Examples

```bash
uv run pytest
uv run mypy && uv run basedpyright src tests
```
