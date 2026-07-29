# arccos(x) Calculator

A from-scratch implementation of `arccos(x)` with a Tkinter GUI,
built for SOEN 6011 (Software Engineering Processes), Deliverable 2.

No functions from Python's `math` module (or numpy/scipy) are used
anywhere in the calculation. Square root and arctangent are both
implemented from first principles (Newton's method and a series
expansion, respectively), and `pi` is derived from that same
arctangent rather than imported.

## Features

- Computes `arccos(x)` for `x` in `[-1, 1]`, in radians
- Entirely self-implemented math core — only arithmetic operators are
  used, no built-in math functions
- Accuracy matches `math.acos` to within machine precision (~1e-15 in
  testing)
- Tkinter GUI with input validation, a read-only result field, and a
  persistent status bar
- Specific, distinguishable error messages for empty input,
  non-numeric input, out-of-domain input, and (in the unlikely event
  of one) a numerical non-convergence
- Fully keyboard-operable: Enter to calculate, Escape to exit,
  Alt-mnemonics on every button
- Custom exception hierarchy (`DomainError`, `ConvergenceError`)
  rather than generic exceptions

## Requirements

- Python 3.9 or later
- Tkinter (included with most standard Python installations; on
  Debian/Ubuntu, install with `sudo apt-get install python3-tk` if
  it's missing)

No third-party packages are required to run the application.

## Running the Application

```bash
cd src
python main.py
```

The application does not depend on any particular IDE or run
configuration — it runs from any terminal with a compatible Python
interpreter on the path.

## Project Structure

```
arccos-calculator/
├── README.md
├── LICENSE
├── .gitignore
├── src/
│   ├── main.py             # Composition root — the only entry point
│   ├── gui.py               # Tkinter presentation layer (no math logic)
│   ├── controller.py        # Orchestrates GUI input against the core
│   ├── arccos_core.py       # calculate_arccos — the function itself
│   ├── math_primitives.py   # From-scratch sqrt, atan, and derived pi
│   └── exceptions.py        # Custom exception hierarchy
├── tests/
│   ├── test_math_primitives.py   # Scaffolded; populated in Deliverable 3
│   └── test_arccos_core.py       # Scaffolded; populated in Deliverable 3
├── docs/
│   └── requirements_v2.md   # Updated requirements (Deliverable 2, Problem 7)
└── assets/                  # Screenshots (styling/debugger/analyzer captures, Deliverable 3)
```

## Architecture

The project is layered so each module has exactly one reason to
change, with dependencies pointing in one direction only:

```
gui.py  →  controller.py  →  arccos_core.py  →  math_primitives.py
                    ↘                    ↙
                     exceptions.py
```

- **`gui.py`** never touches math logic or exception handling — it
  only builds widgets and calls `controller.submit(text)`.
- **`controller.py`** is the only module that knows both "what a raw
  GUI string looks like" and "what `calculate_arccos` expects." It
  parses input, calls the core, and translates any exception into a
  ready-to-display message.
- **`arccos_core.py`** implements `arccos(x)` using only
  `math_primitives`. It has no knowledge of the GUI or controller.
- **`math_primitives.py`** is the only file that implements square
  root and arctangent, so it can be independently audited (no
  built-in math functions anywhere in it) and independently
  unit-tested.
- **`exceptions.py`** defines the shared exception types both the
  core and the controller depend on, avoiding a dependency of one on
  the other.

This separation is what makes the from-scratch constraint auditable
(all of it lives in one file), and what will let Deliverable 3's
unit tests, PEP-8/Pylint compliance, and GUI/UIDP work proceed
independently of one another without touching the math core.

## Testing

Unit tests are scaffolded in `tests/` and will be completed for
Deliverable 3 (Problem 8). The layered architecture means
`math_primitives.py` and `arccos_core.py` can be tested with no
Tkinter dependency at all.

## Code Quality

The codebase is checked against:
- **Flake8** (PEP-8 compliance)
- **Pylint** (static analysis)

Both currently report a clean pass / 10.00-10.00 rating on all
modules in `src/`.

## License

MIT — see [LICENSE](LICENSE).
