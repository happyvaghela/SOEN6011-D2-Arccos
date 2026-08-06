"""Self-contained numerical primitives used to implement arccos(x).

This module deliberately avoids ``math``, ``numpy`` and every other
external mathematical library: each primitive is built from the four
basic arithmetic operations only, as required by the project spec.

Public names:
    ``custom_sqrt`` -- square root via Newton's method.
    ``custom_atan`` -- arctangent via argument reduction plus a
        Maclaurin series.
    ``PI`` -- pi, derived at import time from ``4 * atan(1)``.

The leading-underscore helpers are internal building blocks and are not
part of the module's public surface.
"""

from __future__ import annotations

from exceptions import ConvergenceError

# Default stopping criteria for both iterative methods below. Exposed
# as parameters (not hardcoded inline) so callers -- and future unit
# tests -- can tighten or loosen them without editing the algorithms.
DEFAULT_TOLERANCE: float = 1e-12
DEFAULT_MAX_ITERATIONS: int = 100


def custom_sqrt(
    value: float,
    tolerance: float = DEFAULT_TOLERANCE,
    max_iterations: int = DEFAULT_MAX_ITERATIONS,
) -> float:
    """Compute the square root of a non-negative real number.

    Uses Newton's method (Newton-Raphson applied to the root of
    f(g) = g**2 - value), via the iteration::

        g_next = (g + value / g) / 2

    Convergence is quadratic: the number of correct digits roughly
    doubles each iteration, so ``max_iterations`` exists purely as a
    safety cap and is not expected to be reached in normal use.

    Args:
        value: The non-negative number to take the square root of.
        tolerance: Iteration stops once successive guesses differ by
            less than this amount.
        max_iterations: Maximum number of iterations before giving up
            and raising ConvergenceError.

    Returns:
        The square root of ``value``, accurate to within
        approximately ``tolerance``.

    Raises:
        ValueError: If ``value`` is negative.
        ConvergenceError: If the iteration does not settle within
            ``max_iterations`` steps.
    """
    if value < 0:
        raise ValueError("custom_sqrt requires a non-negative value.")

    if value == 0:
        return 0.0

    # Any positive starting point converges; the midpoint of 1 and
    # ``value`` is a cheap guess that is never zero, so the division
    # below is always safe.
    guess = (value + 1) / 2

    for _ in range(max_iterations):
        next_guess = (guess + value / guess) / 2
        if abs(next_guess - guess) < tolerance:
            return next_guess
        guess = next_guess

    raise ConvergenceError("custom_sqrt", max_iterations)


def _reduce_atan_argument(
    argument: float,
    tolerance: float,
    max_iterations: int,
) -> tuple[float, int]:
    """Shrink a non-negative atan argument below 0.01 via halving.

    Repeatedly applies the tangent half-angle identity so the
    Maclaurin series summed afterwards converges in few terms.
    Returns the reduced argument together with how many halving
    steps were applied, so the caller can undo them at the end
    (multiplying the series result by 2**halving_count).

    Args:
        argument: A non-negative value to reduce.
        tolerance: Passed through to the square root used in each
            halving step.
        max_iterations: Safety cap on the number of halving steps.

    Returns:
        A (reduced_argument, halving_count) pair.
    """
    halving_count = 0
    reduced_argument = argument

    while reduced_argument > 0.01 and halving_count < max_iterations:
        radicand = 1 + reduced_argument * reduced_argument
        sqrt_term = custom_sqrt(radicand, tolerance, max_iterations)
        reduced_argument = reduced_argument / (1 + sqrt_term)
        halving_count += 1

    return reduced_argument, halving_count


def _sum_atan_maclaurin_series(
    reduced_argument: float,
    tolerance: float,
    max_iterations: int,
) -> float:
    """Sum the Maclaurin series for atan of an already-small argument.

    Assumes ``reduced_argument`` is small (see
    _reduce_atan_argument), so the alternating series
    atan(v) = v - v**3/3 + v**5/5 - ... converges quickly.

    Args:
        reduced_argument: A small non-negative value to sum the
            series for.
        tolerance: Summation stops once a term's magnitude drops
            below this amount.
        max_iterations: Maximum number of terms before giving up
            and raising ConvergenceError.

    Returns:
        The series sum, approximating atan(reduced_argument).

    Raises:
        ConvergenceError: If the series does not converge within
            ``max_iterations`` terms.
    """
    term = reduced_argument
    power = reduced_argument
    reduced_argument_squared = reduced_argument * reduced_argument
    series_sum = 0.0
    sign = 1

    for term_index in range(max_iterations):
        series_sum += sign * term
        if abs(term) < tolerance:
            return series_sum
        power *= reduced_argument_squared
        denominator = 2 * (term_index + 1) + 1
        term = power / denominator
        sign *= -1

    raise ConvergenceError("_sum_atan_maclaurin_series", max_iterations)


def _atan_series(
    argument: float,
    tolerance: float = DEFAULT_TOLERANCE,
    max_iterations: int = DEFAULT_MAX_ITERATIONS,
) -> float:
    """Compute atan of a non-negative argument.

    Combines the two halves of the algorithm: reduce the argument
    until it is small, sum the Maclaurin series there, then undo the
    reduction by doubling once per halving step.

    Args:
        argument: A non-negative value to take the arctangent of.
        tolerance: Convergence threshold forwarded to both stages.
        max_iterations: Safety cap forwarded to both stages.

    Returns:
        atan(``argument``) in radians.

    Raises:
        ConvergenceError: If either stage fails to converge.
    """
    reduced_argument, halving_count = _reduce_atan_argument(
        argument, tolerance, max_iterations
    )
    series_sum = _sum_atan_maclaurin_series(
        reduced_argument, tolerance, max_iterations
    )
    return series_sum * (2 ** halving_count)


def _compute_pi(
    tolerance: float = DEFAULT_TOLERANCE,
    max_iterations: int = DEFAULT_MAX_ITERATIONS,
) -> float:
    """Derive pi from the identity ``pi = 4 * atan(1)``.

    Used instead of a hardcoded literal so the constant carries the
    same accuracy as the series that produces every other result.

    Args:
        tolerance: Convergence threshold forwarded to _atan_series.
        max_iterations: Safety cap forwarded to _atan_series.

    Returns:
        An approximation of pi.

    Raises:
        ConvergenceError: If the underlying series fails to converge.
    """
    return 4 * _atan_series(1.0, tolerance, max_iterations)


#: Pi, computed once at import time and reused by every caller.
PI: float = _compute_pi()


def custom_atan(
    value: float,
    tolerance: float = DEFAULT_TOLERANCE,
    max_iterations: int = DEFAULT_MAX_ITERATIONS,
) -> float:
    """Compute the arctangent of any real number.

    Wraps the non-negative _atan_series with the two symmetries that
    extend it to the whole real line: atan is odd, so the sign is
    handled separately, and ``atan(v) = pi/2 - atan(1/v)`` for v > 1
    keeps the series argument within its well-behaved range.

    Args:
        value: The number to take the arctangent of.
        tolerance: Iteration stops once successive terms differ by
            less than this amount.
        max_iterations: Maximum number of iterations before giving up
            and raising ConvergenceError.

    Returns:
        atan(``value``) in radians, in the open interval
        (-pi/2, pi/2).

    Raises:
        ConvergenceError: If the underlying series fails to converge.
    """
    if value == 0:
        return 0.0

    sign = 1 if value > 0 else -1
    magnitude = abs(value)

    if magnitude <= 1:
        result = _atan_series(magnitude, tolerance, max_iterations)
    else:
        # Reflect large arguments back into [0, 1], where the series
        # converges fastest.
        reciprocal = 1 / magnitude
        reciprocal_atan = _atan_series(
            reciprocal, tolerance, max_iterations
        )
        result = PI / 2 - reciprocal_atan

    return sign * result
