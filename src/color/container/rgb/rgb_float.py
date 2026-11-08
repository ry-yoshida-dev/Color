from __future__ import annotations

import random
from dataclasses import dataclass
from typing import TYPE_CHECKING, Self

from typing_extensions import override

from ...types import RgbFloatType
from .rgb import RGB
from .rgb_int import RGB_INT

if TYPE_CHECKING:
    from ..hex import Hex
    from .rgba import RGBA


@dataclass(frozen=True)
class RGB_FLOAT(RGB[RgbFloatType]):
    """
    RGB color with float channels in 0.0-1.0.
    """

    def __post_init__(self) -> None:
        if len(self.value) != 3:
            raise ValueError(f"RGB_FLOAT must have 3 channels (got {len(self.value)})")
        if not all(0.0 <= channel <= 1.0 for channel in (self.r, self.g, self.b)):
            raise ValueError(f"Value must be between 0.0 and 1.0 (got {self.value})")

    @classmethod
    @override
    def create_random(cls) -> Self:
        return cls(value=(random.random(), random.random(), random.random()))

    @property
    @override
    def r(self) -> float:
        """
        Red channel in 0.0-1.0.
        """
        return float(self.value[0])

    @property
    @override
    def g(self) -> float:
        """
        Green channel in 0.0-1.0.
        """
        return float(self.value[1])

    @property
    @override
    def b(self) -> float:
        """
        Blue channel in 0.0-1.0.
        """
        return float(self.value[2])

    @classmethod
    @override
    def from_rgb_int(cls, color: RGB_INT) -> Self:
        return cls(value=(color.r / 255.0, color.g / 255.0, color.b / 255.0))

    @classmethod
    def from_rgba(cls, color: RGBA) -> Self:
        """
        Build from an RGBA color, dropping alpha.

        Parameters
        ----------
        color : RGBA
            The RGBA color.

        Returns
        -------
        Self
            The color with channels in 0.0-1.0.
        """
        return cls.from_rgb_int(color.to_rgb_int)

    @classmethod
    def from_rgb_float(cls, color: RGB_FLOAT) -> Self:
        """
        Copy another RGB float color.

        Parameters
        ----------
        color : RGB_FLOAT
            The color to copy.

        Returns
        -------
        Self
            The copied color.
        """
        return cls(value=color.value)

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
            The color with channels in 0.0-1.0.
        """
        return cls.from_rgb_int(color.to_rgb_int)

    @property
    @override
    def to_rgb_int(self) -> RGB_INT:
        return RGB_INT.from_rgb_float(self)

    def to_rgba(self, alpha: int = 255) -> RGBA:
        """
        Convert to RGBA with the given alpha, rounding each channel to the nearest integer.

        Parameters
        ----------
        alpha : int, default 255
            Alpha channel in 0-255.

        Returns
        -------
        RGBA
            The color with alpha.
        """
        return self.to_rgb_int.to_rgba(alpha=alpha)

    @property
    def to_rgb_float(self) -> RGB_FLOAT:
        """
        Return this color.

        Returns
        -------
        RGB_FLOAT
            This color.
        """
        return self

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
