from dataclasses import dataclass, field

import numpy as np

from .color_converter import ColorConverter
from .palette import CategoricalPalette
from .types import HexType, RgbIntType


@dataclass
class ID2IntColor:
    """
    Assign a color to each identifier and return the same color on later lookups.

    New identifiers get a random color, or with a ``palette`` the palette's colors in the order the identifiers
    first appear, so the first ``len(palette)`` identifiers all get distinct, curated colors.

    Attributes
    ----------
    color_dict : dict[str, RgbIntType]
        RGB color assigned to each identifier so far.
    random_generator : numpy.random.Generator
        Source of new colors when there is no palette. Pass a seeded generator for reproducible colors.
    palette : CategoricalPalette | None
        Colors given out in turn, cycling when exhausted, or None for random colors.
    """

    color_dict: dict[str, RgbIntType] = field(default_factory=dict)
    random_generator: np.random.Generator = field(default_factory=np.random.default_rng)
    palette: CategoricalPalette | None = None

    def get_rgb_int_color(self, id_: str) -> RgbIntType:
        """
        Get the RGB color of the identifier, assigning one on first use.

        Parameters
        ----------
        id_ : str
            Identifier, such as a track ID.

        Returns
        -------
        RgbIntType
            The RGB color of the identifier.
        """
        return self._assign_color(id_=id_)

    def get_bgr_int_color(self, id_: str) -> RgbIntType:
        """
        Get the BGR color of the identifier, assigning one on first use.

        Parameters
        ----------
        id_ : str
            Identifier, such as a track ID.

        Returns
        -------
        RgbIntType
            The color of the identifier with channels in (b, g, r) order.
        """
        return ColorConverter.RGB_INT2BGR_INT(color=self._assign_color(id_=id_))

    def get_hex_color(self, id_: str) -> HexType:
        """
        Get the hex color of the identifier, assigning one on first use.

        Parameters
        ----------
        id_ : str
            Identifier, such as a track ID.

        Returns
        -------
        HexType
            The color of the identifier as ``#rrggbb``.
        """
        return ColorConverter.RGB_INT2HEX(color=self._assign_color(id_=id_))

    def _assign_color(self, id_: str) -> RgbIntType:
        rgb_int_color = self.color_dict.get(id_)
        if rgb_int_color is None:
            if self.palette is None:
                r, g, b = (int(self.random_generator.integers(256)) for _ in range(3))
            else:
                assigned = self.palette.color_of(len(self.color_dict))
                r, g, b = assigned.r, assigned.g, assigned.b
            rgb_int_color = (r, g, b)
            self.color_dict[id_] = rgb_int_color
        return rgb_int_color
