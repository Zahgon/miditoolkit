from __future__ import annotations

import numpy as np
from matplotlib import pyplot as plt

from ..constants import PITCH_ID_TO_NAME
from .utils import pitch_padding

# -------------------------------------------- #
# Global and Customized Parameters
# -------------------------------------------- #

# color maps
NOTE_CMAP = "Greens"
CHROMA_CMAP = "magma"
SM_CMAP = "gray"
PR_CMAP = "gray"

# colors
WHITE_KEY_SATUR = 0.96
BLACK_KEY_SATUR = 0.78

# font size
XLABEL_FONT_SIZE = 2
YLABEL_FONT_SIZE = 5

# set middle C (midi note number 60)
#     ex: set C4 to 60(5th) means set 0(0th) to C-1
OFFSET_OCTAVE = -1


# -------------------------------------------- #
# Main Functions
# -------------------------------------------- #
def plot(
    pianoroll: np.ndarray,
    note_range: tuple[int, int] = (0, 128),
    beat_resolution: int = 24,
    downbeats: int | np.ndarray = 4,
    background_layout: str = "pianoroll",
    grid_layout: str = "x",
    xtick: str = "downbeat",
    ytick: str = "number",
    ytick_interval: int = 12,
    xtick_interval: int = 1,
    x_range: tuple[int, int] | None = None,
    y_range: tuple[int, int] | None = None,
    figsize: tuple[int, int] | None = None,
    dpi: int = 300,
) -> tuple[plt.Figure, plt.Axes]:
    """Plot Pianoroll
    Parameters
    ----------
    pianoroll : np.ndarray
        a tensor with the shape of T(time) x P(pitch).
    note_range : tuple or list
        (start, end) or [start, end]. It indicates the pitch range of
        the input pianoroll. The default is [0, 128], which means there
        is no cropping.
    beat_resolution : int
        the resolution of one beat. It's equivalent to 'ticks per beat' in MIDI
    downbeats : np.ndarray or int
        np.array:
            bool: indicates that if the current beat is a downbeat or not
            int: indices of downbeat
        int:
            num of beats per downbeat
    background_layout : str
        'pianoroll', 'blank'
    grid_layout : str
        'x', 'y', 'both', None
    xtick : str
        'downbeat', 'beat', 'tick', None
    ytick : str
        'number', 'note', None
    ytick_interval : int
        interval between ticks of pitch axis
    xtick_interval : int
        interval between ticks of time axis
    x_range : tuple
        (start, end) or [start, end], None for all
    y_range : tuple
        (start, end) or [start, end], None for all
    figsize : tuple
        (h, w). Using it to customize the output image when the result
        is too large.
    dpi : int
        Dots per inch.
    """
    pass


def plot_chroma(
    chroma: np.ndarray,
    beat_resolution: int = 24,
    downbeats: int | np.ndarray = 4,
    xtick: str = "downbeat",
    ytick: str = "note",
    x_range: tuple[int, int] | None = None,
    xtick_interval: int = 1,
    figsize: tuple[int, int] | None = None,
    dpi: int = 300,
) -> tuple[plt.Figure, plt.Axes]:
    """Plot Chromagram
    Parameters
    ----------
    chroma : np.ndarray
        a tensor with the shape of T(time) x 12.
    beat_resolution : int
        the resolution of one beat. It's equivalent to 'ticks per beat' in MIDI
    downbeats : np.array or int
        np.array:
            bool: indicates that if the current beat is a downbear or not
            int: indices of downbeat
        int:
            num of beats per downbeat
    xtick : str
        'downbeat', 'beat', 'tick', None
    ytick : str
        'number', 'note', None
    xtick_interval : int
        interval between ticks of time axis
    x_range : tuple
        (start, end) or [start, end], None for all
    figsize : tuple
        (h, w). Using it to customize the output image when the result
        is too large.
    dpi : int
        Dots per inch.
    """
    pass


def plot_heatmap(
    to_plot: np.ndarray,
    tick_interval: int | None = None,
    origin: str = "upper",
    figsize: tuple[int, int] | None = None,
    dpi: int = 300,
) -> tuple[plt.Figure, plt.Axes]:
    """Plot Similarity Matrix
    Parameters
    ----------
    to_plot : np.ndarray
        an M x N heatmap matrix. If the input is the self-similarity one,
        the size would be M x M
    tick_interval : int
        interval between ticks of both axis. If the input is None, it will
        be automatically adjusted.
    origin : str
        'upper', 'lower'. Layout of the imshow
    figsize : tuple
        (h, w). Using it to customize the output image when the result
        is too large.
    dpi : int
        Dots per inch.
    """
    pass


# -------------------------------------------- #
# Auxiliary Tools
# -------------------------------------------- #


def plot_grid(ax: plt.Axes, layout: str, which: str = "minor", color="k"):
    # always using 'minor' tick to plot grid
    # argumens check
    pass


def plot_yticks(
    ax: plt.Axes, ytick: str, ytick_interval: int, max_tick, beat_resolution, downbeats
):
    # tick arrangement
    # - ytick, minor for grid
    pass


def plot_xticks(
    ax: plt.Axes,
    xtick: str,
    xtick_interval: int,
    max_tick: int,
    beat_resolution: int,
    downbeats: int | None = None,
):
    # tick arrangement
    # - xtick, minor for beat
    pass


def plot_background(ax: plt.Axes, layout: str, canvas):
    pass


def plot_note_entries(ax: plt.Axes, to_plot):
    # for better color percetion
    pass


def _label_selector(labels, skip):
    pass
