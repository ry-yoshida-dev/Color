from __future__ import annotations

import hashlib
from collections.abc import Sequence
from dataclasses import dataclass
from functools import cached_property

import numpy as np
from numpy.typing import ArrayLike, NDArray

from ..container import RGB_INT, ColorContainer, Hex
from ..types import ColorType
from .palette_preset import PalettePreset


@dataclass(frozen=True)
class CategoricalPalette:
    """
    Ordered colors for categories, assigned to integer keys or string identifiers the same way on every call.

    Key ``k`` gets ``colors[k % len(colors)]``, so class indices or track ids keep their color across frames, runs
    and processes; negative keys wrap around like positive ones.

    Attributes
    ----------
    colors : tuple[ColorContainer[ColorType], ...]
        Colors in key order, in any representation; alpha is ignored.

    Raises
    ------
    ValueError
        If ``colors`` is empty.
    """

    colors: tuple[ColorContainer[ColorType], ...]

    def __post_init__(self) -> None:
        if not self.colors:
            raise ValueError("a palette needs at least one color.")

    @classmethod
    def from_hex(cls, hex_colors: Sequence[str]) -> CategoricalPalette:
        """
        Build a palette from hex strings.

        Parameters
        ----------
        hex_colors : Sequence[str]
            Colors such as ``"#ff8000"``.

        Returns
        -------
        CategoricalPalette
            The palette.

        Raises
        ------
        ValueError
            If ``hex_colors`` is empty or a string is not ``#rrggbb``.
        """
        return cls(colors=tuple(Hex(value=hex_color) for hex_color in hex_colors))

    @classmethod
    def from_preset(cls, preset: PalettePreset) -> CategoricalPalette:
        """
        Build one of the curated palettes.

        Parameters
        ----------
        preset : PalettePreset
            The palette to build.

        Returns
        -------
        CategoricalPalette
            The palette.
        """
        return cls.from_hex(preset.hex_colors)

    def __len__(self) -> int:
        """
        Return the number of colors.
        """
        return len(self.colors)

    @cached_property
    def rgb(self) -> NDArray[np.uint8]:
        """
        The colors as a read-only RGB array, shape (len(colors), 3).
        """
        values: NDArray[np.uint8] = np.array(
            [color.to_rgb_int.value for color in self.colors], dtype=np.uint8
        ).reshape(-1, 3)
        values.setflags(write=False)
        return values

    def color_of(self, key: int) -> RGB_INT:
        """
        Look up the color of one key.

        Parameters
        ----------
        key : int
            Integer key, such as a class index or a track id.

        Returns
        -------
        RGB_INT
            Its color.
        """
        return self.colors[key % len(self.colors)].to_rgb_int

    def colors_of(self, keys: ArrayLike) -> NDArray[np.uint8]:
        """
        Look up the colors of many keys at once.

        Parameters
        ----------
        keys : numpy.typing.ArrayLike
            Integer keys of any shape.

        Returns
        -------
        NDArray[numpy.uint8]
            RGB colors, shape ``keys.shape + (3,)``.

        Raises
        ------
        TypeError
            If ``keys`` are not integers.
        """
        values: NDArray[np.generic] = np.asarray(keys)
        if values.size > 0 and not np.issubdtype(values.dtype, np.integer):
            raise TypeError(f"keys must be integers. got {values.dtype}")
        return self.rgb[np.mod(values.astype(np.int64), len(self.colors))]

    def color_of_id(self, identifier: str) -> RGB_INT:
        """
        Look up the color of a string identifier, the same in every process.

        The identifier is hashed with BLAKE2b, so unlike Python's ``hash`` the color does not change between runs;
        distinct identifiers may share a color.

        Parameters
        ----------
        identifier : str
            Identifier, such as a track name or a class name.

        Returns
        -------
        RGB_INT
            Its color.
        """
        digest: bytes = hashlib.blake2b(
            identifier.encode("utf-8"), digest_size=8
        ).digest()
        return self.color_of(int.from_bytes(digest, "big"))
