"""Core arccos(x) implementation.

Exposes a single public function, ``calculate_arccos``, built on the
hand-rolled primitives in :mod:`math_primitives`. Keeping the maths
here -- free of any input parsing or UI concern -- lets the same
function serve the GUI, the tests, and any future front end.
"""

from __future__ import annotations

from exceptions import DomainError
from math_primitives import PI, custom_atan, custom_sqrt


def calculate_arccos(x: float) -> float:
    """Compute arccos(x) in radians.

    Applies the half-angle identity::

        arccos(x) = 2 * atan(sqrt((1 - x) / (1 + x)))

    which converts the inverse cosine into an arctangent that the
    series in :mod:`math_primitives` can evaluate directly. The two
    endpoints are returned exactly: x = 1 short-circuits before the
    ratio is formed, and x = -1 avoids the division by zero that
    ``1 + x`` would otherwise cause.

    Args:
        x: The cosine value to invert, in the closed interval
            [-1, 1].

    Returns:
        The angle in radians whose cosine is ``x``, in [0, pi].

    Raises:
        DomainError: If ``x`` lies outside [-1, 1], or is NaN.
        ConvergenceError: If an underlying primitive fails to
            converge.
    """
    # NaN is never < -1 or > 1 (every comparison against NaN is
    # False under IEEE 754), so it would otherwise slip past the
    # check below undetected and reach the iterative primitives,
    # which cannot converge on it. ``x != x`` is the standard
    # dependency-free NaN test: it is True only for NaN.
    if x != x or x < -1 or x > 1:  # pylint: disable=comparison-with-itself
        raise DomainError(x)

    if x == 1:
        return 0.0

    if x == -1:
        return PI

    ratio = (1 - x) / (1 + x)
    half_angle_tangent = custom_sqrt(ratio)
    return 2 * custom_atan(half_angle_tangent)
