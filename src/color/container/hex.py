from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Self

from typing_extensions import override

from ..types import HexType
from .base_class import ColorContainer
from .rgb import RGB_FLOAT, RGB_INT, RGBA

_HEX_PATTERN = re.compile(r"#[0-9a-fA-F]{6}")


@dataclass(frozen=True)
class Hex(ColorContainer[HexType]):
    """
    Color as a ``#rrggbb`` string. Upper- and lowercase digits are both accepted.
    """

    def __post_init__(self) -> None:
        if _HEX_PATTERN.fullmatch(self.value) is None:
            raise ValueError(
                f"Hex color must be '#' followed by 6 hexadecimal digits (got {self.value!r})"
            )

    @classmethod
    @override
    def create_random(cls) -> Self:
        return cls.from_rgb_int(RGB_INT.create_random())

    @property
    def r(self) -> int:
        """
        Red channel in 0-255.
        """
        return int(self.value[1:3], 16)

    @property
    def g(self) -> int:
        """
        Green channel in 0-255.
        """
        return int(self.value[3:5], 16)

    @property
    def b(self) -> int:
        """
        Blue channel in 0-255.
        """
        return int(self.value[5:7], 16)

    @classmethod
    @override
    def from_rgb_int(cls, color: RGB_INT) -> Self:
        return cls(value=f"#{color.r:02x}{color.g:02x}{color.b:02x}")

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
            The color as lowercase ``#rrggbb``.
        """
        return cls.from_rgb_int(color.to_rgb_int)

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
            The color as lowercase ``#rrggbb``.
        """
        return cls.from_rgb_int(color.to_rgb_int)

    @classmethod
    def from_hex(cls, color: Hex) -> Self:
        """
        Copy another hex color.

        Parameters
        ----------
        color : Hex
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
        return RGB_INT.from_hex(self)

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
        return RGBA.from_hex(self, alpha=alpha)

    @property
    def to_rgb_float(self) -> RGB_FLOAT:
        """
        Convert to RGB floats.

        Returns
        -------
        RGB_FLOAT
            The color with channels in 0.0-1.0.
        """
        return RGB_FLOAT.from_hex(self)

    @property
    def to_hex(self) -> Hex:
        """
        Return this color.

        Returns
        -------
        Hex
            This color.
        """
        return self
