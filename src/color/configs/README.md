# configs

## Overview

Plain-value configurations of the color types, buildable from YAML or Hydra sections with `DataclassInitializer`
and turned into the runtime objects with `build()`.

## Components

| Component | Description |
| --------- | ----------- |
| [palette.py](./palette.py) | `PaletteConfig`: a palette preset by name or custom hex colors |
| [readable_text_color.py](./readable_text_color.py) | `ReadableTextColorConfig`: dark and light hex text colors and the light-preference threshold |
