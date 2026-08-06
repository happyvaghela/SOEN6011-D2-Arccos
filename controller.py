"""Mediates between the GUI and the arccos calculation.

Holds the input-validation and result-formatting logic that would
otherwise sit inside widget callbacks. Nothing here imports Tkinter,
so the whole layer is testable headlessly and a different front end
could reuse it unchanged: the GUI hands over a raw string and gets
back a :class:`CalculationResult` describing exactly what to display.
"""

from __future__ import annotations

from dataclasses import dataclass

from arccos_core import calculate_arccos
from exceptions import ArccosError


@dataclass(frozen=True)
class CalculationResult:
    """The outcome of one submission, ready to be displayed.

    Frozen so a result cannot be mutated after the controller has
    decided what it says.

    Attributes:
        success: True if the calculation produced an angle, False if
            the input was rejected or the maths failed.
        display_text: Text for the result field; empty on failure.
        status_text: Human-readable status-bar message, describing
            either the success or the specific problem.
    """

    success: bool
    display_text: str
    status_text: str


def _failure_result(status_text: str) -> CalculationResult:
    """Build a failed CalculationResult with an empty display text.

    Every failure path in ArccosController.submit needs the same
    shape (success=False, display_text=""), differing only in the
    status message, so that repeated construction is centralized
    here instead of duplicated at each call site.

    Args:
        status_text: The message explaining what went wrong.

    Returns:
        A CalculationResult marked as failed.
    """
    return CalculationResult(
        success=False,
        display_text="",
        status_text=status_text,
    )


class ArccosController:  # pylint: disable=too-few-public-methods
    """Turns raw user input into a displayable calculation result.

    Stateless: each submission is independent, so a single instance
    can serve the lifetime of the application. Kept to one public
    method (``submit``) by design -- it is the sole entry point the
    GUI needs, and splitting it further would not reduce complexity,
    only spread one cohesive operation across the class.
    """

    def submit(self, raw_input: str) -> CalculationResult:
        """Validate, calculate, and format one user submission.

        Every foreseeable problem -- blank field, unparseable text,
        out-of-domain value, non-convergence -- is converted into a
        failed CalculationResult rather than an exception, so the
        caller has exactly one code path and the GUI never has to
        catch anything.

        Args:
            raw_input: The text as typed, with surrounding whitespace
                still present.

        Returns:
            A CalculationResult describing what to show in the result
            field and the status bar.
        """
        stripped_input = raw_input.strip()

        if not stripped_input:
            return _failure_result(
                "Please enter a number between -1 and 1."
            )

        try:
            input_value = float(stripped_input)
        except ValueError:
            return _failure_result(
                f'"{stripped_input}" is not a valid number. Please '
                f"enter a numeric value, e.g. 0.5 or -1."
            )

        try:
            angle_radians = calculate_arccos(input_value)
        except ArccosError as error:
            return _failure_result(str(error))

        return CalculationResult(
            success=True,
            display_text=f"{angle_radians:.6f} radians",
            status_text=(
                f"Calculated arccos({input_value}) successfully."
            ),
        )
