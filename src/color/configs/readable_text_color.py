from __future__ import annotations

from dataclasses import dataclass

from ..container import Hex
from ..contrast import ReadableTextColor


@dataclass(frozen=True)
class ReadableTextColorConfig:
    """
    Configuration of a :class:`~color.ReadableTextColor` in plain values, for YAML or Hydra configs.

    The defaults build ``ReadableTextColor()``.

    Attributes
    ----------
    dark : str
        Text color for light backgrounds, as ``#rrggbb``.
    light : str
        Text color for dark and saturated backgrounds, as ``#rrggbb``.
    minimum_light_contrast : float
        Contrast ratio from which the light color is preferred, in ``[1, 21]``.
    """

    dark: str = "#141418"
    light: str = "#ffffff"
    minimum_light_contrast: float = 3.0

    def build(self) -> ReadableTextColor:
        """
        Create the text color chooser.

        Returns
        -------
        ReadableTextColor
            The chooser.

        Raises
        ------
        ValueError
            If a color is not ``#rrggbb`` or ``minimum_light_contrast`` is outside ``[1, 21]``.
        """
        return ReadableTextColor(
            dark=Hex(value=self.dark),
            light=Hex(value=self.light),
            minimum_light_contrast=self.minimum_light_contrast,
        )
