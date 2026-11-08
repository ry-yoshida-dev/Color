from __future__ import annotations

import random
from dataclasses import dataclass
from typing import TYPE_CHECKING, Self

from typing_extensions import override

from ...types import RgbIntType
from .rgb import RGB

if TYPE_CHECKING:
    from ..hex import Hex
    from .rgb_float import RGB_FLOAT
    from .rgba import RGBA


@dataclass(frozen=True)
class RGB_INT(RGB[RgbIntType]):
    """
    RGB color with integer channels in 0-255. The other containers convert through this one.
    """

    def __post_init__(self) -> None:
        if len(self.value) != 3:
            raise ValueError(f"RGB_INT must have 3 channels (got {len(self.value)})")
        if not all(0 <= channel <= 255 for channel in (self.r, self.g, self.b)):
            raise ValueError(f"Value must be between 0 and 255 (got {self.value})")

    @classmethod
    @override
    def create_random(cls) -> Self:
        return cls(
            value=(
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

    @classmethod
    @override
    def from_rgb_int(cls, color: RGB_INT) -> Self:
        return cls(value=color.value)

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
            The color without alpha.
        """
        return cls(value=(color.r, color.g, color.b))

    @classmethod
    def from_rgb_float(cls, color: RGB_FLOAT) -> Self:
        """
        Build from RGB floats, rounding each channel to the nearest integer.

        Parameters
        ----------
        color : RGB_FLOAT
            The color with channels in 0.0-1.0.

        Returns
        -------
        Self
            The color with channels in 0-255.
        """
        return cls(
            value=(round(color.r * 255), round(color.g * 255), round(color.b * 255))
        )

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
            The color with channels in 0-255.
        """
        return cls(value=(color.r, color.g, color.b))

    @property
    @override
    def to_rgb_int(self) -> RGB_INT:
        return self

    def to_rgba(self, alpha: int = 255) -> RGBA:
        """
        Convert to RGBA with the given alpha.

        Parameters
        ----------
        alpha : int, default 255
            Alpha channel in 0-255.

        Returns
        -------
        RGBA
            The color with alpha.
        """
        from .rgba import RGBA

        return RGBA.from_rgb_int(self, alpha=alpha)

    @property
    def to_rgb_float(self) -> RGB_FLOAT:
        """
        Convert to RGB floats.

        Returns
        -------
        RGB_FLOAT
            The color with channels in 0.0-1.0.
        """
        from .rgb_float import RGB_FLOAT

        return RGB_FLOAT.from_rgb_int(self)

    @property
    def to_hex(self) -> Hex:
        """
        Convert to a hex color.

        Returns
        -------
        Hex
            The color as ``#rrggbb``.
        """
        from ..hex import Hex

        return Hex.from_rgb_int(self)
