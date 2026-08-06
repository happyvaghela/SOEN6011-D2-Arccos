"""Exception hierarchy for the arccos(x) calculator.

All errors raised by this project derive from :class:`ArccosError`,
so a caller can catch that one type to handle every failure the
calculation can produce. Each subclass builds its own user-facing
message at construction time and keeps the values that caused it as
attributes, so the presentation layer can display an error without
having to reconstruct any context.
"""

from __future__ import annotations


class ArccosError(Exception):
    """Base class for all errors raised by this package.

    Catching this type alone is sufficient for any caller that only
    needs to know "something in the arccos calculation failed,"
    without distinguishing why.
    """


class DomainError(ArccosError):
    """Raised when an input falls outside the domain of arccos.

    arccos(x) is only defined for -1 <= x <= 1; anything else is a
    user-correctable mistake rather than an internal fault, so the
    message names the offending value and the valid range.

    Attributes:
        value: The out-of-range input that triggered the error.
    """

    def __init__(self, value: float) -> None:
        """Build the error from the rejected input.

        Args:
            value: The out-of-range value supplied by the caller.
        """
        message = (
            f"Invalid input: {value}. arccos(x) is only defined for "
            f"-1 <= x <= 1. Please enter a value in that range."
        )
        super().__init__(message)
        self.value = value


class ConvergenceError(ArccosError):
    """Raised when an iterative method exhausts its iteration cap.

    Signals an internal numerical problem rather than bad input, so
    the message says so explicitly to avoid sending the user off to
    debug a perfectly valid entry.

    Attributes:
        method_name: The primitive that failed to converge.
        max_iterations: The cap it ran into.
    """

    def __init__(self, method_name: str, max_iterations: int) -> None:
        """Build the error from the method that gave up.

        Args:
            method_name: Name of the iterative routine that failed.
            max_iterations: The iteration limit that was reached.
        """
        message = (
            f"Calculation error: {method_name} did not converge "
            f"within {max_iterations} iterations. This is an internal "
            f"numerical issue, not a problem with your input."
        )
        super().__init__(message)
        self.method_name = method_name
        self.max_iterations = max_iterations
