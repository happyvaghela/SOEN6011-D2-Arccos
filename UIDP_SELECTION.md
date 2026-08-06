# UIDP Selection — arccos(x) Calculator GUI

**Deliverable 3, Problem 7** — this document records which User
Interface Design Principles (UIDP) were considered for the
`ArccosApp` Tkinter interface, which were selected as primary design
drivers, and the evidence in `gui.py` for each. The accompanying
mind map shows the same decision visually.

## Principles applied

| Principle | Where it shows up in `gui.py` |
|---|---|
| **Visibility of system status** | `_set_status()` updates the status bar on every action (Calculate, Reset), so the current state is always stated in plain text, not left implicit. |
| **Error prevention & recovery** | On a failed submission, `_on_calculate()` applies the `Error.TEntry` style (persistent red border) and pre-selects the input text so the next keystroke replaces it immediately. `_on_input_edited()` clears that error state the moment the user starts retyping, via a `trace_add("write", ...)` callback on the input `StringVar`. |
| **Consistency & standards** | A single set of spacing constants (`_SPACE_TIGHT/DEFAULT/SECTION/OUTER`) and a five-level type scale are used everywhere a gap or font is needed, instead of ad hoc pixel values scattered through the layout code. |
| **Accessibility** | Status messages are prefixed with `"OK: "`/`"Error: "` in addition to being coloured, so outcome is never conveyed by colour alone. Enter/Escape and Alt+C/R/X keyboard shortcuts make every action reachable without a mouse. |

## Principles considered, not made primary

| Principle | Why it wasn't a primary driver |
|---|---|
| **Recognition over recall** | The interface has exactly one input field and one visible action set at a time — there's nothing for the user to recall from a previous screen, so this principle doesn't have much surface area to apply to here. |
| **Aesthetic & minimalist design** | Already satisfied by default: a single-purpose calculator with one input, one output, and three buttons has no extraneous content to strip out — this fell out of the feature set rather than requiring a dedicated design decision. |
| **User control & freedom** | Partially present (Reset clears the form), but a calculator with no multi-step workflow or destructive action has no meaningful "undo" to design for beyond that.

## How this was decided

The four "applied" principles were chosen because they map to
concrete, observable pain points in the D2 baseline GUI: no visual
distinction between a successful and a failed calculation beyond a
one-line status message, inconsistent spacing values scattered
through the layout code, and no keyboard-only path through the
three buttons. Each of the three "not primary" principles was
considered and explicitly set aside because the application's scope
(one field, one action, no persistent state) doesn't create the
conditions those principles are meant to address — they're not
irrelevant in general, just not decision-driving for this specific
interface.
