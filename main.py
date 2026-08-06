"""Entry point for the arccos(x) calculator.

Run ``python main.py`` to launch the GUI. Kept to a single import and
call so the launch path stays obvious and all behaviour lives in the
modules it delegates to.
"""

from __future__ import annotations

from gui import main as run_gui

if __name__ == "__main__":
    run_gui()
