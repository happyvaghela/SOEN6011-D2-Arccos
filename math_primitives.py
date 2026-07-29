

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

   
    guess = (value + 1) / 2

    for _ in range(max_iterations):
        next_guess = (guess + value / guess) / 2
        if abs(next_guess - guess) < tolerance:
            return next_guess
        guess = next_guess

    raise ConvergenceError("custom_sqrt", max_iterations)


def _atan_series(
    argument: float,
    tolerance: float = DEFAULT_TOLERANCE,
    max_iterations: int = DEFAULT_MAX_ITERATIONS,
) -> float:
   
    halvings = 0
    reduced = argument

   
    while reduced > 0.01 and halvings < max_iterations:
        radicand = 1 + reduced * reduced
        inner = custom_sqrt(radicand, tolerance, max_iterations)
        reduced = reduced / (1 + inner)
        halvings += 1

    term = reduced
    power = reduced
    reduced_squared = reduced * reduced
    result = 0.0
    sign = 1

    for n in range(max_iterations):
        result += sign * term
        if abs(term) < tolerance:
            break
        power *= reduced_squared
        denominator = 2 * (n + 1) + 1
        term = power / denominator
        sign *= -1
    else:
        raise ConvergenceError("_atan_series", max_iterations)

    return result * (2 ** halvings)


def _compute_pi(
    tolerance: float = DEFAULT_TOLERANCE,
    max_iterations: int = DEFAULT_MAX_ITERATIONS,
) -> float:
    
    return 4 * _atan_series(1.0, tolerance, max_iterations)



PI: float = _compute_pi()


def custom_atan(
    value: float,
    tolerance: float = DEFAULT_TOLERANCE,
    max_iterations: int = DEFAULT_MAX_ITERATIONS,
) -> float:
   
    if value == 0:
        return 0.0

    sign = 1 if value > 0 else -1
    magnitude = abs(value)

    if magnitude <= 1:
        result = _atan_series(magnitude, tolerance, max_iterations)
    else:
        reciprocal = 1 / magnitude
        reciprocal_atan = _atan_series(
            reciprocal, tolerance, max_iterations
        )
        result = PI / 2 - reciprocal_atan

    return sign * result
