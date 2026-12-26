from __future__ import annotations

from dataclasses import dataclass

from ..palette import CategoricalPalette, PalettePreset


@dataclass(frozen=True)
class PaletteConfig:
    """
    Configuration of a :class:`~color.CategoricalPalette` in plain values, for YAML or Hydra configs.

    Build it with ``DataclassInitializer`` from a section such as ``{"preset": "okabe_ito"}`` or
    ``{"hex_colors": ["#ff0000", "#00ff00"]}``, then call :meth:`build`.

    Attributes
    ----------
    preset : PalettePreset
        Curated palette used when ``hex_colors`` is empty, written by its value, such as ``"vivid"``.
    hex_colors : tuple[str, ...]
        Custom colors as ``#rrggbb`` strings, in key order; when given they replace the preset.
    """

    preset: PalettePreset = PalettePreset.VIVID
    hex_colors: tuple[str, ...] = ()

    def build(self) -> CategoricalPalette:
        """
        Create the palette.

        Returns
        -------
        CategoricalPalette
            The custom colors, or the preset when there are none.

        Raises
        ------
        ValueError
            If a custom color is not ``#rrggbb``.
        """
        if self.hex_colors:
            return CategoricalPalette.from_hex(self.hex_colors)
        return CategoricalPalette.from_preset(self.preset)
