from enum import Enum


class PalettePreset(Enum):
    """
    Curated categorical palettes, each ordered so that neighbouring entries differ clearly.
    """

    VIVID = "vivid"
    """Twenty saturated mid-lightness hues that stand out on photographs."""
    BRIGHT = "bright"
    """Eight light, saturated colors that read well over dark outlines and backgrounds."""
    OKABE_ITO = "okabe_ito"
    """The seven chromatic Okabe-Ito colors, distinguishable with every common color vision deficiency."""
    TABLEAU_10 = "tableau_10"
    """The classic Tableau 10, also matplotlib's default ``tab10`` cycle."""

    @property
    def hex_colors(self) -> tuple[str, ...]:
        """
        Colors of the preset as ``#rrggbb`` strings, in palette order.
        """
        match self:
            case PalettePreset.VIVID:
                return (
                    "#ff3b5c",
                    "#00c2a8",
                    "#ffb000",
                    "#3d7bff",
                    "#a35bff",
                    "#7ed321",
                    "#ff7a1a",
                    "#00b8f0",
                    "#ff4fc2",
                    "#2ec95c",
                    "#ffd23f",
                    "#6c63ff",
                    "#e8453c",
                    "#14d4d4",
                    "#c77dff",
                    "#9bcb3c",
                    "#ff8f70",
                    "#4c9aff",
                    "#f2545b",
                    "#3ccf91",
                )
            case PalettePreset.BRIGHT:
                return (
                    "#33d1ff",
                    "#ff6b5b",
                    "#ffd166",
                    "#7bed9f",
                    "#c084fc",
                    "#ff8fd8",
                    "#5eead4",
                    "#ffa94d",
                )
            case PalettePreset.OKABE_ITO:
                # Okabe and Ito (2008); black is left out, so every entry can back text or mark a dark image.
                return (
                    "#e69f00",
                    "#56b4e9",
                    "#009e73",
                    "#f0e442",
                    "#0072b2",
                    "#d55e00",
                    "#cc79a7",
                )
            case PalettePreset.TABLEAU_10:
                return (
                    "#1f77b4",
                    "#ff7f0e",
                    "#2ca02c",
                    "#d62728",
                    "#9467bd",
                    "#8c564b",
                    "#e377c2",
                    "#7f7f7f",
                    "#bcbd22",
                    "#17becf",
                )
