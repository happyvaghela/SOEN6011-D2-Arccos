# arccos(x) Calculator

**Version:** 1.0.0 ([Semantic Versioning](https://semver.org/))

A from-scratch implementation of `arccos(x)` with a Tkinter GUI,
built for **SOEN 6011 – Software Engineering Processes**, Deliverable 3.

No functions from Python's `math` module (or NumPy/SciPy) are used
anywhere in the calculation. Square root and arctangent are both
implemented from first principles (Newton's method and a series
expansion, respectively), and `π` is derived from that same
arctangent rather than imported.

---

# Features

- Computes `arccos(x)` for values of `x` in the domain `[-1, 1]`
- Returns results in **radians**
- Entirely self-implemented mathematical core (no built-in trigonometric or square-root functions)
- Accuracy comparable to `math.acos` (approximately `1e-15` in testing)
- Tkinter graphical user interface
- Input validation with meaningful error messages
- Read-only result field
- Persistent status bar
- Keyboard shortcuts:
  - **Enter** → Calculate
  - **Escape** → Exit
  - **Alt** mnemonics for all buttons
- Custom exception hierarchy (`DomainError`, `ConvergenceError`)
- Layered software architecture following Software Engineering principles

---

# Requirements

- Python 3.9 or later
- Tkinter (included with most Python installations)

Linux users (Debian/Ubuntu) can install Tkinter using:

```bash
sudo apt-get install python3-tk
```

No third-party libraries are required.

---

# Running the Application

Run the application from the project directory:

```bash
python main.py
```

The application is IDE-independent and can be executed from any terminal with a compatible Python interpreter.

---

# Project Structure

```
arccos-d3/
├── README.md
├── LICENSE
├── .gitignore
├── main.py
├── gui.py
├── controller.py
├── arccos_core.py
├── math_primitives.py
├── exceptions.py
├── version.py
├── requirements_v2.md
├── test_math_primitives.py
├── test_arccos_core.py
├── test_controller.py
└── test_exceptions.py
```

### File Descriptions

| File | Purpose |
|------|---------|
| `main.py` | Application entry point |
| `gui.py` | Tkinter graphical user interface |
| `controller.py` | Connects the GUI with the computational core |
| `arccos_core.py` | Implements the arccos(x) algorithm |
| `math_primitives.py` | Implements square root, arctangent and derives π from scratch |
| `exceptions.py` | Defines custom exception classes |
| `version.py` | Single source of truth for the project's version number |
| `requirements_v2.md` | Updated software requirements document |
| `test_math_primitives.py` | Unit tests for `custom_sqrt`, `custom_atan`, and `PI` |
| `test_arccos_core.py` | Unit tests for the `calculate_arccos` algorithm |
| `test_controller.py` | Unit tests for `ArccosController.submit` |
| `test_exceptions.py` | Unit tests for `DomainError` and `ConvergenceError` |

---

# Software Architecture

The application follows a layered architecture where each module has a single responsibility.

```
gui.py
    │
    ▼
controller.py
    │
    ▼
arccos_core.py
    │
    ▼
math_primitives.py

controller.py ─────► exceptions.py
arccos_core.py ────► exceptions.py
```

## Module Responsibilities

### gui.py

Responsible only for the user interface.

- Creates all widgets
- Reads user input
- Displays results
- Never performs mathematical calculations

---

### controller.py

Acts as the bridge between the GUI and the computation layer.

Responsibilities:

- Validates input
- Converts text into numbers
- Calls the computational core
- Handles exceptions
- Returns user-friendly messages

---

### arccos_core.py

Implements the mathematical algorithm for `arccos(x)`.

Responsibilities:

- Validates mathematical domain
- Computes arccos using only custom mathematical primitives
- Never interacts with the GUI

---

### math_primitives.py

Contains all mathematical building blocks implemented entirely from scratch.

Includes:

- Square root (Newton's Method)
- Arctangent (Taylor Series)
- Derived value of π

No built-in mathematical functions are used.

---

### exceptions.py

Defines shared custom exceptions.

- DomainError
- ConvergenceError

This keeps error handling clean and independent of the GUI.

---

# Design Principles

The project follows several Software Engineering principles:

- Separation of Concerns
- Single Responsibility Principle (SRP)
- Layered Architecture
- Low Coupling
- High Cohesion
- Modular Design
- Reusable Components

Each module has exactly one reason to change, making the project easier to maintain, extend and test.

---

# Testing

The project uses Python's built-in `unittest` framework (PyUnit) and
includes a full suite of **67 tests**:

| Test file | Tests | Covers |
|-----------|------:|--------|
| `test_math_primitives.py` | 29 | `custom_sqrt`, `custom_atan`, `PI` |
| `test_arccos_core.py` | 16 | The `calculate_arccos` algorithm |
| `test_controller.py` | 16 | `ArccosController.submit` |
| `test_exceptions.py` | 6 | `DomainError`, `ConvergenceError` |
| **Total** | **67** | |

Each test module is organized by the kind of input under test: valid
inputs, boundary values, values near boundaries, invalid/out-of-domain
inputs, precision (verified against Python's built-in `math` module as
a trusted oracle), and exception handling.

## Running the tests

Run the entire suite:

```bash
python -m unittest discover
```

Add `-v` for a verbose, test-by-test listing:

```bash
python -m unittest discover -v
```

Run a single test module (e.g. only the `arccos_core` tests):

```bash
python -m unittest test_arccos_core -v
```

Run a single test case or method:

```bash
python -m unittest test_arccos_core.TestCalculateArccos.test_zero -v
```

`gui.py` has no automated tests: it requires a live Tk display, and
the layered architecture (see below) keeps it a thin rendering layer
with no logic of its own to test, deliberately pushing all testable
behaviour down into `controller.py` and below.

---

# Code Quality

The project has been checked using:

- Flake8
- Pylint

Run them from the project directory:

```bash
python -m flake8 .
python -m pylint *.py
```

(On Windows PowerShell, `*.py` is not expanded by the shell for
`flake8`, so pass files individually or use `python -m flake8 .`
to let Flake8 discover files itself.)

The code follows:

- PEP 8 coding style
- Modular software engineering practices
- Readable naming conventions
- Meaningful documentation
- Maintainable architecture

---

# Mathematical Implementation

The implementation avoids using:

- `math.acos()`
- `math.sqrt()`
- `math.atan()`
- NumPy
- SciPy

Instead, all required mathematical functions are implemented manually using numerical methods.

---

# Future Work

Deliverable 3 completed:

- Full unit test implementation (see [Testing](#testing))
- GUI improvements (accessibility, consistency, feedback)
- Static analysis refinements (Flake8, Pylint 10.00/10)
- Additional documentation
- Semantic versioning
- `pdb` debugging preparation
- Generative AI tool usage disclosure (see `GAI_DISCLOSURE.md`)
- UI Design Principle selection (see `UIDP_SELECTION.md`)

Remaining for future deliverables:

- Continuous integration
- Packaging for distribution

---

# License

This project is released under the MIT License.

See the `LICENSE` file for details.