from __future__ import annotations

import colorsys
import random
from dataclasses import dataclass
from typing import TYPE_CHECKING, Self

from typing_extensions import override

from ..types import HsvFloatType
from .base_class import ColorContainer
from .rgb.rgb_int import RGB_INT

if TYPE_CHECKING:
    from .hex import Hex
    from .rgb.rgb_float import RGB_FLOAT


@dataclass(frozen=True)
class HSV(ColorContainer[HsvFloatType]):
    """
    HSV color with hue, saturation, and value in 0.0-1.0, the convention of ``colorsys``.
    """

    def __post_init__(self) -> None:
        if len(self.value) != 3:
            raise ValueError(f"HSV must have 3 channels (got {len(self.value)})")
        if not all(0.0 <= channel <= 1.0 for channel in (self.h, self.s, self.v)):
            raise ValueError(f"Value must be between 0.0 and 1.0 (got {self.value})")

    @classmethod
    @override
    def create_random(cls) -> Self:
        return cls(value=(random.random(), random.random(), random.random()))

    @property
    def h(self) -> float:
        """
        Hue in 0.0-1.0.
        """
        return float(self.value[0])

    @property
    def s(self) -> float:
        """
        Saturation in 0.0-1.0.
        """
        return float(self.value[1])

    @property
    def v(self) -> float:
        """
        Value (brightness) in 0.0-1.0.
        """
        return float(self.value[2])

    @classmethod
    @override
    def from_rgb_int(cls, color: RGB_INT) -> Self:
        return cls(
            value=colorsys.rgb_to_hsv(color.r / 255.0, color.g / 255.0, color.b / 255.0)
        )

    @classmethod
    def from_rgb_float(cls, color: RGB_FLOAT) -> Self:
        """
        Build from RGB floats without rounding.

        Parameters
        ----------
        color : RGB_FLOAT
            The color with channels in 0.0-1.0.

        Returns
        -------
        Self
            The color in HSV.
        """
        return cls(value=colorsys.rgb_to_hsv(color.r, color.g, color.b))

    @classmethod
    def from_hex(cls, color: Hex) -> Self:
        """
        Build from a hex color.

        Parameters
        ----------
        color : Hex
            The color as ``#rrggbb``.

        Returns
        -------
        Self
            The color in HSV.
        """
        return cls.from_rgb_int(color.to_rgb_int)

    @classmethod
    def from_hsv(cls, color: HSV) -> Self:
        """
        Copy another HSV color.

        Parameters
        ----------
        color : HSV
            The color to copy.

        Returns
        -------
        Self
            The copied color.
        """
        return cls(value=color.value)

    @property
    @override
    def to_rgb_int(self) -> RGB_INT:
        return RGB_INT.from_rgb_float(self.to_rgb_float)

    @property
    def to_rgb_float(self) -> RGB_FLOAT:
        """
        Convert to RGB floats without rounding.

        Returns
        -------
        RGB_FLOAT
            The color with channels in 0.0-1.0.
        """
        from .rgb.rgb_float import RGB_FLOAT

        return RGB_FLOAT(value=colorsys.hsv_to_rgb(self.h, self.s, self.v))

    @property
    def to_hex(self) -> Hex:
        """
        Convert to a hex color, rounding each channel to the nearest integer.

        Returns
        -------
        Hex
            The color as ``#rrggbb``.
        """
        return self.to_rgb_int.to_hex

    @property
    def to_hsv(self) -> HSV:
        """
        Return this color.

        Returns
        -------
        HSV
            This color.
        """
        return self
