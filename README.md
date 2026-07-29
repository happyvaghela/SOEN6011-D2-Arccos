# arccos(x) Calculator

A from-scratch implementation of `arccos(x)` with a Tkinter GUI,
built for **SOEN 6011 – Software Engineering Processes**, Deliverable 2.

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
arccos-d2/
├── README.md
├── LICENSE
├── .gitignore
├── main.py
├── gui.py
├── controller.py
├── arccos_core.py
├── math_primitives.py
├── exceptions.py
├── requirements_v2.md
├── test_math_primitives.py
└── test_arccos_core.py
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
| `requirements_v2.md` | Updated software requirements document |
| `test_math_primitives.py` | Unit test scaffold for mathematical primitives |
| `test_arccos_core.py` | Unit test scaffold for arccos implementation |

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

The project includes unit test scaffolds for:

- Mathematical primitives
- arccos(x) implementation

These tests will be fully implemented during Deliverable 3.

The architecture allows the computational core to be tested independently of the GUI.

---

# Code Quality

The project has been checked using:

- Flake8
- Pylint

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

Deliverable 3 will include:

- Complete unit test implementation
- GUI improvements
- Static analysis refinements
- Additional documentation
- Software quality evaluation

---

# License

This project is released under the MIT License.

See the `LICENSE` file for details.