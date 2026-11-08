from __future__ import annotations

import random
from dataclasses import dataclass
from typing import TYPE_CHECKING, Self

from typing_extensions import override

from ...types import RgbaIntType
from .rgb import RGB
from .rgb_int import RGB_INT

if TYPE_CHECKING:
    from ..hex import Hex
    from .rgb_float import RGB_FLOAT


@dataclass(frozen=True)
class RGBA(RGB[RgbaIntType]):
    """
    RGB color with an alpha channel, all integers in 0-255.
    """

    def __post_init__(self) -> None:
        if len(self.value) != 4:
            raise ValueError(f"RGBA must have 4 channels (got {len(self.value)})")
        if not all(
            0 <= channel <= 255 for channel in (self.r, self.g, self.b, self.alpha)
        ):
            raise ValueError(f"Value must be between 0 and 255 (got {self.value})")

    @classmethod
    @override
    def create_random(cls) -> Self:
        return cls(
            value=(
                random.randint(0, 255),
                random.randint(0, 255),
                random.randint(0, 255),
                random.randint(0, 255),
            )
        )

    @property
    @override
    def r(self) -> int:
        """
        Red channel in 0-255.
        """
        return int(self.value[0])

    @property
    @override
    def g(self) -> int:
        """
        Green channel in 0-255.
        """
        return int(self.value[1])

    @property
    @override
    def b(self) -> int:
        """
        Blue channel in 0-255.
        """
        return int(self.value[2])

    @property
    def alpha(self) -> int:
        """
        Alpha channel in 0-255.
        """
        return int(self.value[3])

    @classmethod
    @override
    def from_rgb_int(cls, color: RGB_INT, alpha: int = 255) -> Self:
        """
        Build from RGB integers with the given alpha.

        Parameters
        ----------
        color : RGB_INT
            The color with channels in 0-255.
        alpha : int, default 255
            Alpha channel in 0-255.

        Returns
        -------
        Self
            The color with alpha.
        """
        return cls(value=(color.r, color.g, color.b, alpha))

    @classmethod
    def from_rgba(cls, color: RGBA) -> Self:
        """
        Copy another RGBA color.

        Parameters
        ----------
        color : RGBA
            The color to copy.

        Returns
        -------
        Self
            The copied color.
        """
        return cls(value=color.value)

    @classmethod
    def from_rgb_float(cls, color: RGB_FLOAT, alpha: int = 255) -> Self:
        """
        Build from RGB floats with the given alpha, rounding each channel to the nearest integer.

        Parameters
        ----------
        color : RGB_FLOAT
            The color with channels in 0.0-1.0.
        alpha : int, default 255
            Alpha channel in 0-255.

        Returns
        -------
        Self
            The color with alpha.
        """
        return cls.from_rgb_int(color.to_rgb_int, alpha=alpha)

    @classmethod
    def from_hex(cls, color: Hex, alpha: int = 255) -> Self:
        """
        Build from a hex color with the given alpha.

        Parameters
        ----------
        color : Hex
            The color as ``#rrggbb``.
        alpha : int, default 255
            Alpha channel in 0-255.

        Returns
        -------
        Self
            The color with alpha.
        """
        return cls.from_rgb_int(color.to_rgb_int, alpha=alpha)

    @property
    @override
    def to_rgb_int(self) -> RGB_INT:
        return RGB_INT.from_rgba(self)

    @property
    def to_rgba(self) -> RGBA:
        """
        Return this color.

        Returns
        -------
        RGBA
            This color.
        """
        return self

    @property
    def to_rgb_float(self) -> RGB_FLOAT:
        """
        Convert to RGB floats, dropping alpha.

        Returns
        -------
        RGB_FLOAT
            The color with channels in 0.0-1.0.
        """
        return self.to_rgb_int.to_rgb_float

    @property
    def to_hex(self) -> Hex:
        """
        Convert to a hex color, dropping alpha.

        Returns
        -------
        Hex
            The color as ``#rrggbb``.
        """
        return self.to_rgb_int.to_hex
