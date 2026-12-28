# Changelog

All notable changes are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/); before 1.0.0, a minor version may break
the API.

## [Unreleased]

## [0.4.0] - 2026-12-28

### Changed

- **Breaking:** classes named like colors or conversion functions are named after what they do. Behavior is unchanged.

  | Before | After |
  |---|---|
  | `ReadableTextColor` | `TextColorChooser` |
  | `ID2IntColor` | `IdColorAssigner` |
  | `Ratio2IntColor` | `RatioColorMapper` |
  | `color.contrast.readable_text_color` | `color.contrast.text_color_chooser` |
  | `color.id2color` | `color.id_assigner` |
  | `color.ratio2colors` | `color.ratio_mapper` |

## [0.3.0] - 2026-12-27

### Removed

- **Breaking:** `CategoricalPalette.color_of_id`; map identifiers to integer keys and use `color_of` or `colors_of`.
- **Breaking:** `ID2IntColor.palette`; new identifiers always get a random color.

## [0.2.0] - 2026-12-26

### Added

- `CategoricalPalette` builds directly from a YAML or Hydra section with `DataclassInitializer`:
  `{preset: okabe_ito}` or `{colors: [{value: '#ff0000'}, ...]}`; the defaults build the vivid preset.
- `CategoricalPalette.preset` and `CategoricalPalette.resolved_colors`, the colors keys are assigned
  (the custom colors when given, otherwise the preset's).
- `CategoricalPalette.from_colors` builds a palette from colors in any representation.

### Changed

- `CategoricalPalette.colors` is `tuple[Hex, ...]` of custom colors and may be empty, in which case
  `preset` supplies the colors; build palettes of other representations with `from_colors`.

### Removed

- `PaletteConfig` and the `color.configs` package: `CategoricalPalette` itself is the YAML section
  (`hex_colors: ['#ff0000']` becomes `colors: [{value: '#ff0000'}]`, and `.build()` is no longer needed).
