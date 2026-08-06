"""Tkinter front end for the arccos(x) calculator.

Owns the window, its widgets, and the keyboard shortcuts, and nothing
else: every submission is delegated to :class:`ArccosController`, and
this module only decides how the returned result is rendered. Run it
directly, or via ``main.py``, to launch the application.
"""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from controller import ArccosController
from version import __version__

# --- Window geometry -------------------------------------------------
_WINDOW_TITLE = f"arccos(x) Calculator v{__version__}"
_WINDOW_MIN_WIDTH = 480
_WINDOW_MIN_HEIGHT = 320

# --- Spacing -----------------------------------------------------------
# One small scale, reused everywhere a gap is needed, so spacing stays
# consistent instead of scattering unrelated pixel values through the
# layout code below.
_SPACE_TIGHT = 4
_SPACE_DEFAULT = 8
_SPACE_SECTION = 16
_SPACE_OUTER = 20

# --- Typography --------------------------------------------------------
_FONT_FAMILY = "Helvetica"
_TITLE_FONT = (_FONT_FAMILY, 18, "bold")
_LABEL_FONT = (_FONT_FAMILY, 12)
_ENTRY_FONT = (_FONT_FAMILY, 14)
_RESULT_FONT = (_FONT_FAMILY, 14, "bold")
_STATUS_FONT = (_FONT_FAMILY, 11)

# --- Palette -------------------------------------------------------------
# Every pair below meets WCAG AA contrast: >= 4.5:1 for text against
# its background, >= 3:1 for the entry/focus borders against theirs.
_COLOR_BACKGROUND = "#f4f6f8"
_COLOR_TEXT = "#1a1a1a"
_COLOR_SUCCESS = "#1b5e20"
_COLOR_ERROR = "#b3261e"
_COLOR_SURFACE = "#e0e4e8"
_COLOR_ENTRY_BG = "#ffffff"
_COLOR_BORDER = "#8a9099"
_COLOR_ACCENT = "#0a5ca8"

# --- Widget style names --------------------------------------------------
_ENTRY_STYLE = "TEntry"
_ENTRY_ERROR_STYLE = "Error.TEntry"

# Status messages are prefixed with a word as well as coloured, so
# the outcome never depends on colour perception alone. Plain ASCII
# text, rather than a symbol/icon, renders identically on every
# platform and font.
_STATUS_SUCCESS_PREFIX = "OK: "
_STATUS_ERROR_PREFIX = "Error: "


class ArccosApp(tk.Tk):  # pylint: disable=too-few-public-methods
    """The main application window.

    Lays out an input field, a read-only result field, the
    Calculate/Reset/Exit buttons, and a status bar, then routes each
    Calculate to the controller and reflects the result back into the
    widgets -- including a persistent red border and refocused,
    pre-selected input on failure, so a rejected entry is fast to fix.

    Has no public methods by design: as a Tk subclass, its behaviour
    is driven by widget event bindings (button commands, key
    shortcuts) rather than by an external API callers invoke
    directly -- the same reasoning that justifies the equivalent
    suppression on ArccosController.
    """

    _controller: ArccosController
    _input_value: tk.StringVar
    _input_entry: ttk.Entry
    _output_value: tk.StringVar
    _output_entry: ttk.Entry
    _status_value: tk.StringVar

    def __init__(self) -> None:
        """Create the window, build its widgets, and focus the input."""
        super().__init__()
        self._controller = ArccosController()

        self.title(_WINDOW_TITLE)
        self.configure(bg=_COLOR_BACKGROUND)
        self.minsize(_WINDOW_MIN_WIDTH, _WINDOW_MIN_HEIGHT)

        self._build_widgets()
        self._bind_shortcuts()

        self._input_entry.focus_set()

    def _configure_styles(self) -> None:
        """Configure the ttk theme and every custom widget style.

        Uses 'clam' as the base theme because it is the theme most
        consistent about honouring custom colours across platforms --
        the native Windows and macOS themes ignore most style
        overrides, which would make the palette and focus indicators
        below inconsistent from one machine to the next.
        """
        style = ttk.Style(self)
        style.theme_use("clam")

        style.configure("TFrame", background=_COLOR_BACKGROUND)
        style.configure(
            "Title.TLabel",
            background=_COLOR_BACKGROUND,
            foreground=_COLOR_TEXT,
            font=_TITLE_FONT,
        )
        style.configure(
            "Field.TLabel",
            background=_COLOR_BACKGROUND,
            foreground=_COLOR_TEXT,
            font=_LABEL_FONT,
        )

        # Entries: a white field with a neutral border normally, and
        # an accent border while focused, so keyboard users can always
        # tell which field is active.
        style.configure(
            "TEntry",
            fieldbackground=_COLOR_ENTRY_BG,
            foreground=_COLOR_TEXT,
            bordercolor=_COLOR_BORDER,
            lightcolor=_COLOR_BORDER,
            darkcolor=_COLOR_BORDER,
            padding=_SPACE_TIGHT,
        )
        style.map(
            "TEntry",
            bordercolor=[("focus", _COLOR_ACCENT)],
            lightcolor=[("focus", _COLOR_ACCENT)],
            darkcolor=[("focus", _COLOR_ACCENT)],
        )

        # A dedicated style applied to the input field after a failed
        # submission: a persistent red border, independent of focus,
        # so the error stays visible even if the user tabs away.
        style.configure(
            "Error.TEntry",
            fieldbackground=_COLOR_ENTRY_BG,
            foreground=_COLOR_TEXT,
            bordercolor=_COLOR_ERROR,
            lightcolor=_COLOR_ERROR,
            darkcolor=_COLOR_ERROR,
            padding=_SPACE_TIGHT,
        )
        style.map(
            "Error.TEntry",
            bordercolor=[("focus", _COLOR_ERROR)],
            lightcolor=[("focus", _COLOR_ERROR)],
            darkcolor=[("focus", _COLOR_ERROR)],
        )

        # Buttons: the same surface colour as the status bar for a
        # consistent visual language, with an accent fill on hover or
        # keyboard focus so the interactive state is always visible.
        style.configure(
            "TButton",
            background=_COLOR_SURFACE,
            foreground=_COLOR_TEXT,
            font=_LABEL_FONT,
            padding=(_SPACE_DEFAULT, _SPACE_TIGHT),
            bordercolor=_COLOR_BORDER,
        )
        style.map(
            "TButton",
            background=[
                ("pressed", _COLOR_ACCENT),
                ("active", _COLOR_ACCENT),
            ],
            foreground=[
                ("pressed", _COLOR_ENTRY_BG),
                ("active", _COLOR_ENTRY_BG),
            ],
            bordercolor=[("focus", _COLOR_ACCENT)],
        )

    def _build_widgets(self) -> None:
        """Create and lay out every widget in the window.

        The content sits in a padded frame at row 0 and the status bar
        spans row 1, so the status bar stays flush with the window
        edge while the content keeps its margin. Row and column
        weights let the fields stretch when the window is resized.

        Tab order follows creation order, which here matches the
        visual top-to-bottom reading order -- input, result, then
        Calculate, Reset, Exit -- so keyboard navigation needs no
        extra wiring to feel predictable.
        """
        self._configure_styles()

        container = ttk.Frame(self, padding=_SPACE_OUTER)
        container.grid(row=0, column=0, sticky="nsew")
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        # --- Title -----------------------------------------------------
        title_label = ttk.Label(
            container, text=_WINDOW_TITLE, style="Title.TLabel"
        )
        title_label.grid(
            row=0, column=0, sticky="w", pady=(0, _SPACE_SECTION)
        )

        # --- Input -----------------------------------------------------
        # The label states the accepted range up front, so the domain
        # rule is visible before an error can be triggered.
        input_label = ttk.Label(
            container,
            text="Enter x (a number between -1 and 1):",
            style="Field.TLabel",
        )
        input_label.grid(row=1, column=0, sticky="w")

        self._input_value = tk.StringVar()
        self._input_value.trace_add("write", self._on_input_edited)
        self._input_entry = ttk.Entry(
            container,
            textvariable=self._input_value,
            font=_ENTRY_FONT,
            style=_ENTRY_STYLE,
        )
        self._input_entry.grid(
            row=2,
            column=0,
            sticky="ew",
            pady=(_SPACE_TIGHT, _SPACE_SECTION),
        )

        # --- Output ------------------------------------------------------
        output_label = ttk.Label(
            container, text="Result:", style="Field.TLabel"
        )
        output_label.grid(row=3, column=0, sticky="w")

        # Read-only rather than disabled: the text stays selectable
        # and copyable, but cannot be edited into a misleading value.
        # Bold, at the same size as the input, so the answer reads as
        # the focal point of the window rather than a secondary field.
        self._output_value = tk.StringVar()
        self._output_entry = ttk.Entry(
            container,
            textvariable=self._output_value,
            font=_RESULT_FONT,
            state="readonly",
        )
        self._output_entry.grid(
            row=4,
            column=0,
            sticky="ew",
            pady=(_SPACE_TIGHT, _SPACE_SECTION),
        )

        # --- Actions -----------------------------------------------------
        # `underline` marks each button's mnemonic character -- C, R,
        # and the x of Exit -- matched by the Alt+<letter> bindings in
        # _bind_shortcuts. Equal column weights keep the buttons the
        # same width.
        button_row = ttk.Frame(container)
        button_row.grid(
            row=5, column=0, sticky="ew", pady=(0, _SPACE_SECTION)
        )
        button_row.grid_columnconfigure((0, 1, 2), weight=1)

        calculate_button = ttk.Button(
            button_row,
            text="Calculate",
            underline=0,
            command=self._on_calculate,
        )
        calculate_button.grid(
            row=0, column=0, sticky="ew", padx=(0, _SPACE_DEFAULT)
        )

        reset_button = ttk.Button(
            button_row,
            text="Reset",
            underline=0,
            command=self._on_reset,
        )
        reset_button.grid(row=0, column=1, sticky="ew", padx=_SPACE_DEFAULT)

        exit_button = ttk.Button(
            button_row,
            text="Exit",
            underline=1,
            command=self._on_exit,
        )
        exit_button.grid(
            row=0, column=2, sticky="ew", padx=(_SPACE_DEFAULT, 0)
        )

        # --- Status bar ----------------------------------------------
        # Parented to the window, not `container`, so it spans the
        # full width without the container's padding.
        self._status_value = tk.StringVar(value="Ready.")
        status_bar = ttk.Label(
            self,
            textvariable=self._status_value,
            font=_STATUS_FONT,
            background=_COLOR_SURFACE,
            foreground=_COLOR_TEXT,
            anchor="w",
            padding=(_SPACE_DEFAULT, _SPACE_TIGHT),
            relief="sunken",
        )
        status_bar.grid(row=1, column=0, sticky="ew")

    def _bind_shortcuts(self) -> None:
        """Bind keyboard shortcuts for the primary actions.

        Enter/Return triggers Calculate from anywhere in the window,
        and Escape triggers Exit, so keyboard-only users never need
        the mouse for the two most common actions. Alt+<letter>
        mirrors each button's underlined mnemonic (Alt+C, Alt+R,
        Alt+X) -- ttk does not wire that up on its own the way Tk
        menus do, so it is bound explicitly here to match what the
        underline visually promises.
        """
        self.bind("<Return>", lambda _event: self._on_calculate())
        self.bind("<Escape>", lambda _event: self._on_exit())
        self.bind("<Alt-c>", lambda _event: self._on_calculate())
        self.bind("<Alt-r>", lambda _event: self._on_reset())
        self.bind("<Alt-x>", lambda _event: self._on_exit())

    def _on_calculate(self) -> None:
        """Handle the Calculate action: submit input to the controller.

        On failure, the input field gets a persistent red border and
        keyboard focus returns to it with its text pre-selected, so
        the next keystroke replaces the rejected value immediately --
        error recovery without an extra click.
        """
        result = self._controller.submit(self._input_value.get())

        self._set_output(result.display_text)
        self._set_status(result.status_text, success=result.success)

        if result.success:
            self._input_entry.configure(style=_ENTRY_STYLE)
        else:
            self._input_entry.configure(style=_ENTRY_ERROR_STYLE)
            self._input_entry.focus_set()
            self._input_entry.selection_range(0, tk.END)

    def _on_reset(self) -> None:
        """Clear the input and output fields and reset the status bar."""
        self._input_value.set("")
        self._set_output("")
        self._set_status("Ready.", success=None)
        self._input_entry.focus_set()

    def _on_exit(self) -> None:
        """Close the application."""
        self.destroy()

    def _on_input_edited(self, *_trace_args: object) -> None:
        """Clear the input field's error styling once it is edited.

        Fired on every write to ``_input_value`` -- typing, pasting,
        or Reset -- so a red border from a previous failed submission
        never lingers past the moment the user starts correcting it.
        """
        self._input_entry.configure(style=_ENTRY_STYLE)

    def _set_output(self, text: str) -> None:
        """Write ``text`` into the read-only output field.

        Writes through the bound StringVar rather than the widget,
        which works regardless of the Entry's ``readonly`` state and
        so avoids toggling that state back and forth on every update.

        Args:
            text: The text to display; empty string clears the field.
        """
        self._output_value.set(text)

    def _set_status(self, message: str, success: bool | None) -> None:
        """Update the status bar text and colour.

        Args:
            message: The text to display.
            success: True for a successful calculation, False for an
                error, or None for a neutral state (e.g. after Reset).
                Colour and a leading symbol both supplement the
                message but are never the only way the outcome is
                conveyed -- the text itself always states the result
                plainly, so nothing is lost for colour-blind users.
        """
        if success is True:
            status_color = _COLOR_SUCCESS
            prefix = _STATUS_SUCCESS_PREFIX
        elif success is False:
            status_color = _COLOR_ERROR
            prefix = _STATUS_ERROR_PREFIX
        else:
            status_color = _COLOR_TEXT
            prefix = ""
        self._status_value.set(prefix + message)
        # The status bar is the only widget in row 1, column 0 of the
        # window grid; re-fetching it avoids holding a second
        # reference to a widget built in _build_widgets.
        for status_widget in self.grid_slaves(row=1, column=0):
            status_widget.configure(foreground=status_color)


def main() -> None:
    """Launch the arccos(x) calculator GUI."""
    app = ArccosApp()
    app.mainloop()


if __name__ == "__main__":
    main()
