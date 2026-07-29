

from __future__ import annotations


class ArccosError(Exception):
    """Base class for all errors raised by this package.

    Catching this type alone is sufficient for any caller that only
    needs to know "something in the arccos calculation failed,"
    without distinguishing why.
    """


class DomainError(ArccosError):
    

    def __init__(self, value: float) -> None:
        
        message = (
            f"Invalid input: {value}. arccos(x) is only defined for "
            f"-1 <= x <= 1. Please enter a value in that range."
        )
        super().__init__(message)
        self.value = value


class ConvergenceError(ArccosError):
  

    def __init__(self, method_name: str, max_iterations: int) -> None:
        
        message = (
            f"Calculation error: {method_name} did not converge "
            f"within {max_iterations} iterations. This is an internal "
            f"numerical issue, not a problem with your input."
        )
        super().__init__(message)
        self.method_name = method_name
        self.max_iterations = max_iterations
