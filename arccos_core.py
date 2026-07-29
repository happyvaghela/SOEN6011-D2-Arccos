

from __future__ import annotations

from exceptions import DomainError
from math_primitives import PI, custom_atan, custom_sqrt


def calculate_arccos(x: float) -> float:
    
    if x < -1 or x > 1:
        raise DomainError(x)

    if x == 1:
        return 0.0

    if x == -1:
        return PI

    ratio = (1 - x) / (1 + x)
    half_angle_tangent = custom_sqrt(ratio)
    return 2 * custom_atan(half_angle_tangent)
