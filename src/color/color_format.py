from __future__ import annotations

import builtins
from enum import Enum
from types import UnionType

import numpy as np

from .container import HSV, RGB_FLOAT, RGB_INT, RGBA, ColorContainer, Hex
from .types import (
    ColorType,
    HexType,
    HsvFloatType,
    RgbaIntType,
    RgbFloatType,
    RgbIntType,
)


class ColorFormat(Enum):
    """
    Representation of a raw color value, and the container class that holds it.
    """

    RGB_INT = "rgb_int"
    RGB_FLOAT = "rgb_float"
    RGBA_INT = "rgba_int"
    HEX = "hex"
    HSV = "hsv"

    @property
    def type(self) -> UnionType | builtins.type[str]:
        """
        Allowed raw value shapes for the format.

        Returns
        -------
        UnionType | type[str]
            ``tuple | ndarray`` for the RGB and HSV formats, or ``str`` for HEX. ``HSV`` and ``RGB_FLOAT``
            share the same shape; only the container decides how the channels are interpreted.
        """
        match self:
            case ColorFormat.RGB_INT:
                return RgbIntType
            case ColorFormat.RGB_FLOAT:
                return RgbFloatType
            case ColorFormat.RGBA_INT:
                return RgbaIntType
            case ColorFormat.HEX:
                return HexType
            case ColorFormat.HSV:
                return HsvFloatType

    @property
    def container_class(self) -> builtins.type[ColorContainer[ColorType]]:
        """
        Container class that holds values of the format.

        Returns
        -------
        type[ColorContainer[ColorType]]
            One of ``RGB_INT``, ``RGB_FLOAT``, ``RGBA``, ``Hex``, and ``HSV``.
        """
        match self:
            case ColorFormat.RGB_INT:
                return RGB_INT
            case ColorFormat.RGB_FLOAT:
                return RGB_FLOAT
            case ColorFormat.RGBA_INT:
                return RGBA
            case ColorFormat.HEX:
                return Hex
            case ColorFormat.HSV:
                return HSV

    @classmethod
    def from_color(cls, color: object) -> ColorFormat:
        """
        Infer the format of a raw color value.

        Parameters
        ----------
        color : object
            A ``str``, a tuple of three or four numbers, or a 1-D ndarray with three or four channels.

        Returns
        -------
        ColorFormat
            The inferred format. Three float channels are always ``RGB_FLOAT``, because they cannot be told
            apart from HSV; build HSV values with the ``HSV`` container directly.

        Raises
        ------
        ValueError
            If ``color`` does not match any supported format.
        """
        match color:
            case str():
                return cls.HEX
            case (int(), int(), int(), int()):
                return cls.RGBA_INT
            case (int(), int(), int()):
                return cls.RGB_INT
            case (float() | int(), float() | int(), float() | int()):
                return cls.RGB_FLOAT
            case np.ndarray():
                return cls._from_array(color)
            case _:
                raise ValueError(f"Invalid color value: {color!r}")

    @classmethod
    def _from_array(
        cls, color: np.ndarray[tuple[int, ...], np.dtype[np.generic]]
    ) -> ColorFormat:
        if color.ndim != 1:
            raise ValueError(f"Color array must be 1D, got {color.ndim}D")
        channel_count = color.shape[0]
        is_integer = np.issubdtype(color.dtype, np.integer)
        is_floating = np.issubdtype(color.dtype, np.floating)
        match (channel_count, is_integer, is_floating):
            case (4, True, _):
                return cls.RGBA_INT
            case (3, True, _):
                return cls.RGB_INT
            case (3, _, True):
                return cls.RGB_FLOAT
            case _:
                raise ValueError(
                    f"Unsupported array shape or dtype: shape={color.shape}, dtype={color.dtype}"
                )
