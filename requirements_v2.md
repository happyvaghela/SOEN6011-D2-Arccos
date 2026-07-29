# Updated Requirements — Deliverable 2 (Problem 7)

This document updates the Deliverable 1 requirements based on what
Deliverable 2 / Problem 5 actually required to build. Per the D1
persona (goal-directed template, Aarav Mehta — robotics grad student
needing quick, accurate angle calculations with clear error
messages), each change below is traced back to a specific decision
made while implementing Problem 5, not introduced independently.

Original D1 requirements are preserved in the D1 slides; this file
shows only what changed and why.

## Functional Requirements (FR)

| ID | Requirement | Status | Reason for change |
|----|---|---|---|
| FR-01 | The system shall accept a numeric value `x` entered into a GUI text field. | **Revised** | D1 specified console input; Problem 5 mandates a Tkinter GUI, so input now arrives via `ArccosApp`'s entry widget instead of `input()`. |
| FR-02 | The system shall verify that `x` is within `[-1, 1]` and raise a `DomainError` if not. | **Revised** | Behaviour unchanged, but the mechanism is now a typed exception (`DomainError`) rather than a raised `ValueError`, so the controller can distinguish domain problems from other failure modes. |
| FR-03 | The system shall compute `arccos(x)` using only self-implemented arithmetic — no built-in or library math functions. | **New** | Direct consequence of Problem 5's "from scratch" constraint: `math.sqrt`/`math.atan`/`math.pi` are replaced by `custom_sqrt`, `custom_atan`, and a derived `PI` in `math_primitives.py`. |
| FR-04 | The system shall display the result, in radians, in a read-only GUI output field. | **Revised** | Console `print` replaced by `ArccosApp`'s output `Entry`, chosen specifically as a focusable/selectable field rather than a static label. |
| FR-05 | The system shall display a specific, helpful error message for each distinct failure mode: empty input, non-numeric input, out-of-domain input, and numerical non-convergence. | **Revised** | D1 had one generic error path. Building the exception hierarchy (`DomainError`, `ConvergenceError`) for Problem 5 made it natural — and necessary for a good persona fit — to surface a distinct message per cause via the GUI status bar. |
| FR-06 | The system shall allow the user to perform another calculation via a **Reset** control, or terminate the application via an **Exit** control. | **Revised** | Replaces the console's `'q'`-to-quit loop; split into two explicit GUI controls because a GUI has no equivalent of "just type something else and press Enter to continue," and Reset/Exit are distinct actions a mouse-driven user expects. |
| FR-07 | The system shall support triggering **Calculate** and **Exit** via keyboard (Enter and Escape respectively), in addition to mouse clicks. | **New** | Added while building the GUI to keep it usable without a mouse, consistent with the persona's "simple interface" goal. |

## Non-Functional Requirements (NFR)

| ID | Requirement | Status | Reason for change |
|----|---|---|---|
| NFR-01 | The system shall provide numerically accurate output, matching `math.acos` to within machine precision (~1e-12 or better) across the domain. | **Revised** | D1's NFR-01 was a general accuracy statement; D2 requires a concrete, testable bound, since accuracy now depends on the tolerance/iteration parameters of `custom_sqrt` and `custom_atan` rather than a trusted library call. |
| NFR-02 | The system shall provide clear, distinguishable messages in the GUI status bar for both successful and failed calculations. | **Revised** | Console message requirement carried over to the GUI status bar; extended per FR-05 to require distinct wording per failure type. |
| NFR-03 | All iterative numerical methods shall terminate within a fixed maximum number of iterations, raising `ConvergenceError` rather than looping indefinitely. | **New** | Direct consequence of implementing Newton's method and a series expansion from scratch — unlike a library call, these can in principle fail to converge, so a bounded-iteration guarantee is now a requirement, not an implementation detail. |
| NFR-04 | The GUI shall remain fully operable by keyboard alone and shall never convey success/failure through colour alone. | **New** | Added to reflect the accessibility considerations built into `gui.py` (mnemonics, Enter/Escape bindings, text-first status messages). |

## Explicit Assumptions

| ID | Assumption | Status |
|----|---|---|
| A1 | Python 3.x environment | Unchanged |
| A2 | ~~Textual / Console interface~~ **Graphical interface (Tkinter)** | **Revised** |
| A3 | Input represents a real number | Unchanged |
| A4 | Output is displayed in radians | Unchanged |
| A5 | Single-user interaction | Unchanged |
| A6 | The application runs fully offline, with no network dependency | **New** |

## Traceability Summary

Every revised or new requirement above traces to a specific decision
forced by Problem 5's "from scratch" and "Tkinter GUI" constraints —
none were changed speculatively. FR-03 and NFR-01/NFR-03 trace to the
custom `sqrt`/`atan` implementation; FR-01, FR-04, FR-06, FR-07, and
NFR-04 trace to the GUI replacing the console interface; FR-05 and
NFR-02 trace to the exception hierarchy introduced to support both.
