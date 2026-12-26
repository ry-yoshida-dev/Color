from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from numpy.typing import ArrayLike, NDArray

from ..container import RGB_INT, ColorContainer
from ..types import ColorType
from .wcag_contrast import WCAGContrast


@dataclass(frozen=True)
class ReadableTextColor:
    """
    Chooses a dark or a light text color for each background, such as a label plate, by WCAG contrast.

    The light color is chosen whenever its contrast reaches ``minimum_light_contrast``, because light text on
    saturated backgrounds reads as cleaner even where dark text would contrast slightly more; otherwise the color
    with the higher contrast is chosen, so yellow backgrounds get dark text and blue or red ones light text.

    Attributes
    ----------
    dark : ColorContainer[ColorType]
        Text color for light backgrounds.
    light : ColorContainer[ColorType]
        Text color for dark and saturated backgrounds.
    minimum_light_contrast : float
        Contrast ratio from which the light color is preferred; 21 always picks the higher contrast.

    Raises
    ------
    ValueError
        If ``minimum_light_contrast`` is outside ``[1, 21]``, the range of contrast ratios.
    """

    dark: ColorContainer[ColorType] = RGB_INT(value=(20, 20, 24))
    light: ColorContainer[ColorType] = RGB_INT(value=(255, 255, 255))
    minimum_light_contrast: float = 3.0

    def __post_init__(self) -> None:
        if not 1.0 <= self.minimum_light_contrast <= 21.0:
            raise ValueError(
                f"minimum_light_contrast must be in [1, 21]. got {self.minimum_light_contrast}"
            )

    def is_dark_on(self, backgrounds: ArrayLike) -> NDArray[np.bool_]:
        """
        Decide for each background whether the dark text color is chosen.

        Parameters
        ----------
        backgrounds : numpy.typing.ArrayLike
            Integer RGB background colors in 0-255, shape (..., 3).

        Returns
        -------
        NDArray[numpy.bool_]
            Whether the dark color is chosen, shape (...).

        Raises
        ------
        TypeError
            If ``backgrounds`` are not integers.
        ValueError
            If the last axis does not hold three channels or a channel is outside 0-255.
        """
        dark_contrast: NDArray[np.float64] = WCAGContrast.contrast_ratio(
            backgrounds, self._rgb(self.dark)
        )
        light_contrast: NDArray[np.float64] = WCAGContrast.contrast_ratio(
            backgrounds, self._rgb(self.light)
        )
        return (dark_contrast > light_contrast) & (
            light_contrast < self.minimum_light_contrast
        )

    def for_backgrounds(self, backgrounds: ArrayLike) -> NDArray[np.uint8]:
        """
        Choose the text color for each background.

        Parameters
        ----------
        backgrounds : numpy.typing.ArrayLike
            Integer RGB background colors in 0-255, shape (..., 3).

        Returns
        -------
        NDArray[numpy.uint8]
            RGB text colors, shape (..., 3).

        Raises
        ------
        TypeError
            If ``backgrounds`` are not integers.
        ValueError
            If the last axis does not hold three channels or a channel is outside 0-255.
        """
        is_dark: NDArray[np.bool_] = self.is_dark_on(backgrounds)
        return np.where(
            is_dark[..., np.newaxis], self._rgb(self.dark), self._rgb(self.light)
        ).astype(np.uint8)

    def for_background(
        self, background: ColorContainer[ColorType]
    ) -> ColorContainer[ColorType]:
        """
        Choose the text color for one background.

        Parameters
        ----------
        background : ColorContainer[ColorType]
            Background color in any representation; alpha is ignored.

        Returns
        -------
        ColorContainer[ColorType]
            ``dark`` or ``light``.
        """
        return self.dark if bool(self.is_dark_on(self._rgb(background))) else self.light

    @staticmethod
    def _rgb(color: ColorContainer[ColorType]) -> NDArray[np.uint8]:
        rgb: RGB_INT = color.to_rgb_int
        return np.array([rgb.r, rgb.g, rgb.b], dtype=np.uint8)
