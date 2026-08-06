# Generative AI Tool Usage Disclosure

**Project:** arccos(x) Calculator — SOEN 6011, Deliverable 3
**Tool used:** Claude (Anthropic), accessed via the Claude.ai chat
interface and, for local static-analysis commands, Claude Code
(evidenced by `.claude/settings.local.json` in this repository)

This document discloses every problem in Deliverable 3 where a
generative AI (GAI) tool was used, in line with the project's GAI
policy (Section 4.2). For each use, the prompt is characterized
using the **CASTROFF framework** (Tavakoli, 2026) — Constraints,
Audience, Structure, Tone, Role, Output format, Focus, Function —
followed by a plain-language explanation of what the tool produced
and how it was evaluated before being kept.

---

## Problem 7 — PEP-8, Flake8, Pylint, pdb, Semantic Versioning, GUI/UIDP

### Use 1 — PEP-8 / Flake8 cleanup

- **Constraints:** No functionality changes; the arccos algorithm
  must remain byte-for-byte the same; only formatting may change.
- **Audience:** The requester (student), for direct use in the repo.
- **Structure:** A numbered list of the specific PEP-8 categories to
  fix (indentation, line length, imports, blank lines, naming,
  spacing).
- **Tone:** Direct, instructional.
- **Role:** The tool was asked to act as a code formatter/linter,
  not a redesigner.
- **Output format:** Full modified source files, returned as
  downloadable files.
- **Focus:** Whitespace and blank-line violations flagged by Flake8.
- **Function:** Corrective — fix a defined, tool-verifiable set of
  violations.

**What the tool produced:** removal of trailing whitespace and
collapsing of excess blank lines across all six production modules.
**Verification before acceptance:** Flake8 was re-run and confirmed
zero violations; a whitespace-insensitive diff against the prior
version confirmed no logic changed; the calculator's output values
were re-checked against known results (`arccos(1)`, `arccos(-1)`,
`arccos(0.5)`, etc.) to confirm they were unchanged.

### Use 2 — Code quality improvement (naming, duplication, complexity)

- **Constraints:** No functionality change; the mathematical
  algorithm must not be simplified or altered.
- **Audience:** Student, for direct integration.
- **Structure:** A list of quality dimensions to address (variable
  names, function names, duplicate code, complexity, organization).
- **Tone:** Direct.
- **Role:** Code reviewer / refactoring assistant.
- **Output format:** Modified source files only, for the files
  actually changed.
- **Focus:** `controller.py`'s duplicated failure-result
  construction, `gui.py`'s duplicate status-set call,
  `math_primitives.py`'s single function performing two
  responsibilities.
- **Function:** Corrective/organizational — no new features.

**What the tool produced:** a `_failure_result()` helper in
`controller.py`; removal of a dead duplicate line in `gui.py`; a
split of `_atan_series` into `_reduce_atan_argument` and
`_sum_atan_maclaurin_series` in `math_primitives.py`.
**Verification before acceptance:** Flake8 stayed clean; the
calculator's output values were re-verified identical to the
pre-refactor version for the same test inputs.

### Use 3 — Unit test generation (also applies to Problem 8, below)

*(See Problem 8 section — the same interaction covered both
`test_arccos_core.py`/`test_math_primitives.py`, which satisfy
Problem 8's requirement directly.)*

### Use 4 — pdb debugging walkthrough

- **Constraints:** Use only the project's actual `calculate_arccos`
  function; produce a genuine, reproducible debugging session, not a
  simulated transcript.
- **Audience:** Student, working interactively in a Windows
  PowerShell terminal.
- **Structure:** Step-by-step numbered instructions, one pdb command
  at a time, with the expected output described for each step.
- **Tone:** Patient, procedural — the student was new to pdb and
  needed each command explained individually after several failed
  attempts (e.g. abbreviated commands like `b`/`c`/`n`/`p` not
  registering as expected in their terminal, and a breakpoint set
  before the target function had been imported).
- **Role:** Debugging tutor.
- **Output format:** Plain numbered steps, no code file produced.
- **Focus:** Setting a breakpoint on `calculate_arccos`, inspecting
  `x` and `ratio` mid-execution.
- **Function:** Instructional — the actual debugging session was
  run by the student on their own machine; the tool did not execute
  pdb itself.

**What the tool produced:** a corrected, working sequence of pdb
commands (`break calculate_arccos` after first stepping past the
import; `continue`; `print(x)`; `next`; `print(ratio)`).
**Verification:** the student ran each command and confirmed the
actual printed values (`x = 0.87`, `ratio = 0.0695...`) matched what
the tool predicted, before saving the screenshot.

### Use 5 — Semantic Versioning guidance

- **Constraints:** Follow semver.org's MAJOR.MINOR.PATCH rules
  exactly.
- **Audience:** Student, unfamiliar with semantic versioning.
- **Structure:** A short rule explanation, then exact git commands.
- **Tone:** Direct.
- **Role:** Git/versioning advisor.
- **Output format:** Command-line instructions only.
- **Focus:** Choosing an appropriate version bump for the D3 changes
  and creating/pushing the corresponding git tag.
- **Function:** Instructional/procedural.

**What the tool produced:** the `version.py` single-source-of-truth
module and the recommendation to tag the D3 commit `v1.1.0` (a
backward-compatible addition of tests/docs over the `v1.0.0` D2
baseline). **Verification:** the student is responsible for
confirming the tag was actually created and pushed to GitHub.

### Use 6 — GUI accessibility and UIDP improvements

- **Constraints:** Do not change the controller/GUI contract; keep
  all existing behavior working.
- **Audience:** Student.
- **Structure:** Open-ended request to review and improve GUI
  accessibility.
- **Tone:** Direct.
- **Role:** UI/accessibility reviewer.
- **Output format:** Modified `gui.py`.
- **Focus:** Color-independent status feedback, persistent
  error-state styling, keyboard operability, WCAG-informed color
  choices.
- **Function:** Corrective/additive UI improvement.

**What the tool produced:** the `_STATUS_SUCCESS_PREFIX`/
`_STATUS_ERROR_PREFIX` text labels (so outcome is never color-only),
the `Error.TEntry` persistent red-border style, the
`_on_input_edited` auto-clearing trace callback, and Alt+C/R/X
keyboard mnemonics. **Verification:** the student is responsible for
independently verifying the specific hex colors used meet WCAG AA
contrast ratios, as this claim was not independently checked by the
tool (see the accompanying code review's Section 4).

---

## Problem 8 — Unit Testing

- **Constraints:** Tests must exercise real behavior (the existing
  test files contained only placeholder `assertTrue(True)` tests);
  use Python's `unittest` framework as required by the spec.
- **Audience:** Student, for direct inclusion in the repo.
- **Structure:** One test file per production module, organized by
  input category (valid, boundary, near-boundary, invalid,
  precision, exception handling).
- **Tone:** Direct.
- **Role:** Test author.
- **Output format:** Complete `test_*.py` files.
- **Focus:** `calculate_arccos`, `custom_sqrt`, `custom_atan`,
  `ArccosController.submit`, and the custom exception classes.
- **Function:** Generative — new test content, not present before.

**What the tool produced:** `test_arccos_core.py`,
`test_math_primitives.py`, `test_controller.py`, and
`test_exceptions.py`, plus (in a later session) two additional tests
covering the NaN domain-validation fix. **Verification:** every test
was actually executed (`pytest`/`coverage`) and confirmed passing,
with 100% statement coverage on all four non-GUI production modules,
before being accepted into the project.

---

## What Was Not Delegated to GAI

The specific numerical algorithms — Newton's method for
`custom_sqrt`, the Maclaurin-series-with-argument-reduction approach
for `custom_atan`, and the half-angle identity used in
`calculate_arccos` — were the student's own algorithm selections
from Deliverable 1/2 and were not altered in substance by any D3 GAI
interaction; every GAI use above was explicitly constrained to
preserve the existing mathematical logic unchanged, and this was
independently re-verified after each change by comparing computed
output values before and after.

---

## Non-Use

No generative AI tool was used to write the project's persona (D1),
select requirements language, or make the D1/D2 algorithm-choice
decisions — those predate the D3 interactions disclosed here and are
not covered by this document.
