from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import TYPE_CHECKING, Generic, Self

from ..types import ColorType, ColorValueT_co

if TYPE_CHECKING:
    from .rgb.rgb_int import RGB_INT


@dataclass(frozen=True)
class ColorContainer(ABC, Generic[ColorValueT_co]):
    """
    Immutable color value in one representation, convertible to the others through RGB integers.

    Attributes
    ----------
    value : ColorValueT_co
        The raw color value. Each subclass validates its channel count and ranges on construction.
    """

    value: ColorValueT_co

    @classmethod
    @abstractmethod
    def create_random(cls) -> Self:
        """
        Create a container with uniformly random channels.

        Returns
        -------
        Self
            The random color.
        """

    @property
    @abstractmethod
    def to_rgb_int(self) -> RGB_INT:
        """
        Convert the color to RGB integers.

        Returns
        -------
        RGB_INT
            The color with channels in 0-255.
        """

    @classmethod
    @abstractmethod
    def from_rgb_int(cls, color: RGB_INT) -> Self:
        """
        Build the container from RGB integers.

        Parameters
        ----------
        color : RGB_INT
            The color with channels in 0-255.

        Returns
        -------
        Self
            The converted color.
        """

    @classmethod
    def register(cls, color: ColorType) -> ColorContainer[ColorType]:
        """
        Wrap a raw color value in the container of its inferred format.

        Parameters
        ----------
        color : ColorType
            Raw color value. Three float channels are treated as RGB floats, not HSV.

        Returns
        -------
        ColorContainer[ColorType]
            One of ``RGB_INT``, ``RGB_FLOAT``, ``RGBA``, and ``Hex``.

        Raises
        ------
        ValueError
            If the format cannot be inferred or the channels are out of range.
        """
        from ..color_format import ColorFormat

        return ColorFormat.from_color(color).container_class(value=color)
