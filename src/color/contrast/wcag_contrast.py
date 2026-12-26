import numpy as np
from numpy.typing import ArrayLike, NDArray

_LUMINANCE_WEIGHTS: NDArray[np.float64] = np.array(
    [0.2126, 0.7152, 0.0722], dtype=np.float64
)
"""Rec. 709 weights of linear red, green and blue in the relative luminance."""


class WCAGContrast:
    """
    Relative luminance and contrast ratio of sRGB colors, as WCAG 2 defines them.

    Channels are linearized with the sRGB transfer function (threshold 0.04045, as in IEC 61966-2-1). Contrast
    ratios run from 1 (equal luminance) to 21 (black on white); WCAG asks for at least 4.5 for body text and 3
    for large text.
    """

    @staticmethod
    def relative_luminance(colors: ArrayLike) -> NDArray[np.float64]:
        """
        Compute the relative luminance of sRGB colors.

        Parameters
        ----------
        colors : numpy.typing.ArrayLike
            Integer RGB colors in 0-255, shape (..., 3).

        Returns
        -------
        NDArray[numpy.float64]
            Luminance in ``[0, 1]``, shape (...).

        Raises
        ------
        TypeError
            If ``colors`` are not integers.
        ValueError
            If the last axis does not hold three channels or a channel is outside 0-255.
        """
        values: NDArray[np.generic] = np.asarray(colors)
        if values.ndim == 0 or values.shape[-1] != 3:
            raise ValueError(f"colors must have shape (..., 3). got {values.shape}")
        if values.size > 0 and not np.issubdtype(values.dtype, np.integer):
            raise TypeError(f"colors must be integers in 0-255. got {values.dtype}")
        channels: NDArray[np.float64] = values.astype(np.float64)
        if bool(((channels < 0.0) | (channels > 255.0)).any()):
            raise ValueError("color channels must be in 0-255.")
        encoded: NDArray[np.float64] = channels / 255.0
        linear: NDArray[np.float64] = np.where(
            encoded <= 0.04045, encoded / 12.92, ((encoded + 0.055) / 1.055) ** 2.4
        )
        return linear @ _LUMINANCE_WEIGHTS

    @staticmethod
    def contrast_ratio(first: ArrayLike, second: ArrayLike) -> NDArray[np.float64]:
        """
        Compute the contrast ratio between pairs of sRGB colors; the order of each pair does not matter.

        Parameters
        ----------
        first : numpy.typing.ArrayLike
            Integer RGB colors in 0-255, shape (..., 3).
        second : numpy.typing.ArrayLike
            Integer RGB colors in 0-255, broadcastable against ``first``.

        Returns
        -------
        NDArray[numpy.float64]
            Ratios in ``[1, 21]``, of the broadcast shape without the channel axis.

        Raises
        ------
        TypeError
            If the colors are not integers.
        ValueError
            If the colors do not hold three channels, a channel is outside 0-255 or the shapes do not broadcast.
        """
        first_luminance: NDArray[np.float64] = WCAGContrast.relative_luminance(first)
        second_luminance: NDArray[np.float64] = WCAGContrast.relative_luminance(second)
        lighter: NDArray[np.float64] = np.maximum(first_luminance, second_luminance)
        darker: NDArray[np.float64] = np.minimum(first_luminance, second_luminance)
        return (lighter + 0.05) / (darker + 0.05)
