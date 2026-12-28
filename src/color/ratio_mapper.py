import math
from dataclasses import dataclass, field

from .color_converter import ColorConverter
from .types import RgbIntType


def _default_colors() -> list[RgbIntType]:
    return [
        (139, 0, 0),  # dark red
        (178, 34, 34),  # firebrick
        (255, 69, 0),  # orange red
        (255, 140, 0),  # dark orange
        (255, 165, 0),  # orange
        (255, 215, 0),  # gold
        (173, 255, 47),  # green yellow
        (127, 255, 0),  # chartreuse
        (50, 205, 50),  # lime green
        (0, 206, 209),  # dark turquoise
    ]


@dataclass
class RatioColorMapper:
    """
    Map a ratio in [0, 1], such as a confidence score, to one of equally wide color bins.

    Attributes
    ----------
    colors : list[RgbIntType]
        RGB colors from the lowest bin to the highest. The default runs from dark red to turquoise in ten bins.
    """

    colors: list[RgbIntType] = field(default_factory=_default_colors)

    def __post_init__(self) -> None:
        if not self.colors:
            raise ValueError("colors must contain at least one color")

    def get_rgb_int_color(self, ratio: float) -> RgbIntType:
        """
        Get the RGB color of the bin that contains the ratio.

        Parameters
        ----------
        ratio : float
            Value in [0, 1]. A ratio of 1 falls in the highest bin.

        Returns
        -------
        RgbIntType
            The RGB color of the bin.

        Raises
        ------
        ValueError
            If ``ratio`` is outside [0, 1] or NaN.
        """
        if math.isnan(ratio) or not 0.0 <= ratio <= 1.0:
            raise ValueError(f"ratio must be in [0, 1] (got {ratio})")
        bin_count = len(self.colors)
        return self.colors[min(int(ratio * bin_count), bin_count - 1)]

    def get_bgr_int_color(self, ratio: float) -> RgbIntType:
        """
        Get the BGR color of the bin that contains the ratio.

        Parameters
        ----------
        ratio : float
            Value in [0, 1]. A ratio of 1 falls in the highest bin.

        Returns
        -------
        RgbIntType
            The color of the bin with channels in (b, g, r) order.

        Raises
        ------
        ValueError
            If ``ratio`` is outside [0, 1] or NaN.
        """
        return ColorConverter.RGB_INT2BGR_INT(color=self.get_rgb_int_color(ratio=ratio))
