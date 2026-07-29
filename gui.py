

from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from controller import ArccosController


_WINDOW_TITLE = "arccos(x) Calculator"
_WINDOW_MIN_WIDTH = 480
_WINDOW_MIN_HEIGHT = 320

_FONT_FAMILY = "Helvetica"
_TITLE_FONT = (_FONT_FAMILY, 18, "bold")
_LABEL_FONT = (_FONT_FAMILY, 12)
_ENTRY_FONT = (_FONT_FAMILY, 14)
_STATUS_FONT = (_FONT_FAMILY, 10)


_COLOR_BACKGROUND = "#f4f6f8"
_COLOR_TEXT = "#1a1a1a"
_COLOR_SUCCESS = "#1b5e20"
_COLOR_ERROR = "#b3261e"
_COLOR_STATUS_BG = "#e0e4e8"


class ArccosApp(tk.Tk):
   

    def __init__(self) -> None:
        
        super().__init__()
        self._controller = ArccosController()

        self.title(_WINDOW_TITLE)
        self.configure(bg=_COLOR_BACKGROUND)
        self.minsize(_WINDOW_MIN_WIDTH, _WINDOW_MIN_HEIGHT)

        self._build_widgets()
        self._bind_shortcuts()

        self._input_entry.focus_set()

    def _build_widgets(self) -> None:
        container = ttk.Frame(self, padding=20)
        container.grid(row=0, column=0, sticky="nsew")
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        style = ttk.Style(self)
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

        # --- Title -----------------------------------------------------
        title_label = ttk.Label(
            container, text=_WINDOW_TITLE, style="Title.TLabel"
        )
        title_label.grid(row=0, column=0, sticky="w", pady=(0, 16))

        
        input_label = ttk.Label(
            container,
            text="Enter x (a number between -1 and 1):",
            style="Field.TLabel",
        )
        input_label.grid(row=1, column=0, sticky="w")

        self._input_value = tk.StringVar()
        self._input_entry = ttk.Entry(
            container,
            textvariable=self._input_value,
            font=_ENTRY_FONT,
        )
        self._input_entry.grid(
            row=2, column=0, sticky="ew", pady=(4, 16)
        )

        # --- Output ------------------------------------------------------
        output_label = ttk.Label(
            container, text="Result:", style="Field.TLabel"
        )
        output_label.grid(row=3, column=0, sticky="w")

        self._output_value = tk.StringVar()
       
        self._output_entry = ttk.Entry(
            container,
            textvariable=self._output_value,
            font=_ENTRY_FONT,
            state="readonly",
        )
        self._output_entry.grid(
            row=4, column=0, sticky="ew", pady=(4, 16)
        )

        button_row = ttk.Frame(container)
        button_row.grid(row=5, column=0, sticky="ew", pady=(0, 16))
        button_row.grid_columnconfigure((0, 1, 2), weight=1)

        
        calculate_button = ttk.Button(
            button_row,
            text="Calculate",
            underline=0,
            command=self._on_calculate,
        )
        calculate_button.grid(row=0, column=0, sticky="ew", padx=(0, 8))

        reset_button = ttk.Button(
            button_row,
            text="Reset",
            underline=0,
            command=self._on_reset,
        )
        reset_button.grid(row=0, column=1, sticky="ew", padx=8)

        exit_button = ttk.Button(
            button_row,
            text="Exit",
            underline=1,
            command=self._on_exit,
        )
        exit_button.grid(row=0, column=2, sticky="ew", padx=(8, 0))

       
        self._status_value = tk.StringVar(value="Ready.")
        status_bar = ttk.Label(
            self,
            textvariable=self._status_value,
            font=_STATUS_FONT,
            background=_COLOR_STATUS_BG,
            foreground=_COLOR_TEXT,
            anchor="w",
            padding=(8, 4),
            relief="sunken",
        )
        status_bar.grid(row=1, column=0, sticky="ew")

    def _bind_shortcuts(self) -> None:
        """Bind keyboard shortcuts for the primary actions.

        Enter/Return triggers Calculate from anywhere in the window,
        and Escape triggers Exit, so keyboard-only users never need
        the mouse for the two most common actions.
        """
        self.bind("<Return>", lambda _event: self._on_calculate())
        self.bind("<Escape>", lambda _event: self._on_exit())

    def _on_calculate(self) -> None:
        """Handle the Calculate action: submit input to the controller."""
        result = self._controller.submit(self._input_value.get())

        self._set_output(result.display_text)
        self._set_status(result.status_text, success=result.success)

    def _on_reset(self) -> None:
        """Clear the input and output fields and reset the status bar."""
        self._input_value.set("")
        self._set_output("")
        self._set_status("Ready.", success=None)
        self._input_entry.focus_set()

    def _on_exit(self) -> None:
        """Close the application."""
        self.destroy()

    def _set_output(self, text: str) -> None:
        """Write ``text`` into the read-only output field.

        The field must be temporarily set to normal state to update
        its content, since Tkinter does not allow writing to a
        ``readonly`` Entry's textvariable directly through the widget
        -- only through its bound StringVar, which is safe regardless
        of the widget's state. Kept explicit here for clarity.
        """
        self._output_value.set(text)

    def _set_status(self, message: str, success: bool | None) -> None:
        """Update the status bar text and colour.

        Args:
            message: The text to display.
            success: True for a successful calculation, False for an
                error, or None for a neutral state (e.g. after Reset).
                Colour supplements the message but is never the only
                way the outcome is conveyed -- the text itself always
                states the result plainly.
        """
        self._status_value.set(message)
        if success is True:
            color = _COLOR_SUCCESS
        elif success is False:
            color = _COLOR_ERROR
        else:
            color = _COLOR_TEXT
        self._status_value.set(message)
        for widget in self.grid_slaves(row=1, column=0):
            widget.configure(foreground=color)


def main() -> None:
    """Launch the arccos(x) calculator GUI."""
    app = ArccosApp()
    app.mainloop()


if __name__ == "__main__":
    main()
