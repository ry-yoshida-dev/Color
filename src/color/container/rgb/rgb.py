from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import TypeVar

from ...types import RgbaIntType, RgbFloatType, RgbIntType
from ..base_class import ColorContainer

RgbValueT_co = TypeVar(
    "RgbValueT_co", bound=RgbIntType | RgbFloatType | RgbaIntType, covariant=True
)


@dataclass(frozen=True)
class RGB(ColorContainer[RgbValueT_co], ABC):
    """
    Base class for colors stored as red, green, and blue channels (``RGB_INT``, ``RGB_FLOAT``, ``RGBA``).
    """

    @property
    @abstractmethod
    def r(self) -> float:
        """
        Red channel.
        """

    @property
    @abstractmethod
    def g(self) -> float:
        """
        Green channel.
        """

    @property
    @abstractmethod
    def b(self) -> float:
        """
        Blue channel.
        """
