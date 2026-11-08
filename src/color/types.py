from typing import TypeAlias, TypeVar

import numpy as np
from numpy.typing import NDArray

RgbIntType: TypeAlias = tuple[int, int, int] | NDArray[np.integer]
RgbFloatType: TypeAlias = tuple[float, float, float] | NDArray[np.floating]
RgbaIntType: TypeAlias = tuple[int, int, int, int] | NDArray[np.integer]
HexType: TypeAlias = str
HsvFloatType: TypeAlias = tuple[float, float, float] | NDArray[np.floating]
ColorType: TypeAlias = RgbIntType | RgbFloatType | RgbaIntType | HexType | HsvFloatType

ColorValueT_co = TypeVar("ColorValueT_co", bound=ColorType, covariant=True)
