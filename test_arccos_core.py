"""Unit tests for :mod:`arccos_core`.

Organized by the kind of input under test: valid, boundary,
near-boundary, out-of-domain, precision, and exception handling.
Reference values come from Python's built-in ``math`` module, used
here purely as a trusted oracle to verify the from-scratch
implementation under test.
"""

import math
import unittest

from arccos_core import calculate_arccos
from exceptions import ArccosError, DomainError

# Test method names are written to be self-describing (e.g.
# ``test_value_just_below_upper_boundary``), so a docstring on each
# one would only restate the name.
# pylint: disable=missing-function-docstring


class TestCalculateArccos(unittest.TestCase):
    """Tests for ``calculate_arccos``."""

    # --- Valid inputs ----------------------------------------------

    def test_zero(self) -> None:
        self.assertAlmostEqual(
            calculate_arccos(0.0), math.acos(0.0), places=9
        )

    def test_positive_fraction(self) -> None:
        self.assertAlmostEqual(
            calculate_arccos(0.5), math.acos(0.5), places=9
        )

    def test_negative_fraction(self) -> None:
        self.assertAlmostEqual(
            calculate_arccos(-0.5), math.acos(-0.5), places=9
        )

    def test_irrational_fraction(self) -> None:
        self.assertAlmostEqual(
            calculate_arccos(1 / 3), math.acos(1 / 3), places=9
        )

    # --- Boundary values ---------------------------------------------

    def test_upper_boundary_returns_zero_exactly(self) -> None:
        self.assertEqual(calculate_arccos(1.0), 0.0)

    def test_lower_boundary_returns_pi(self) -> None:
        self.assertAlmostEqual(calculate_arccos(-1.0), math.pi, places=9)

    # --- Values near boundary values -----------------------------------

    def test_value_just_below_upper_boundary(self) -> None:
        value = 1 - 1e-9
        self.assertAlmostEqual(
            calculate_arccos(value), math.acos(value), places=9
        )

    def test_value_just_above_lower_boundary(self) -> None:
        value = -1 + 1e-9
        self.assertAlmostEqual(
            calculate_arccos(value), math.acos(value), places=9
        )

    # --- Out-of-domain inputs -------------------------------------------

    def test_slightly_above_upper_boundary_raises_domain_error(self):
        with self.assertRaises(DomainError):
            calculate_arccos(1.0000001)

    def test_slightly_below_lower_boundary_raises_domain_error(self):
        with self.assertRaises(DomainError):
            calculate_arccos(-1.0000001)

    def test_far_out_of_domain_raises_domain_error(self) -> None:
        with self.assertRaises(DomainError):
            calculate_arccos(100.0)

    def test_domain_error_reports_offending_value(self) -> None:
        with self.assertRaises(DomainError) as context:
            calculate_arccos(2.5)
        self.assertEqual(context.exception.value, 2.5)

    # --- Precision verification ------------------------------------------

    def test_precision_across_the_full_domain(self) -> None:
        for hundredth in range(-100, 101):
            value = hundredth / 100
            with self.subTest(value=value):
                self.assertAlmostEqual(
                    calculate_arccos(value), math.acos(value), places=9
                )

    # --- Exception handling -----------------------------------------------

    def test_domain_error_is_catchable_as_arccos_error(self) -> None:
        with self.assertRaises(ArccosError):
            calculate_arccos(2.0)

    # --- NaN input -----------------------------------------------------
    # NaN compares False against every bound (-1 < NaN and NaN < 1 are
    # both False under IEEE 754), so it must be rejected by an
    # explicit check rather than the ordinary range comparison, or it
    # would silently reach the iterative primitives instead of being
    # correctly reported as an invalid input.

    def test_nan_raises_domain_error(self) -> None:
        with self.assertRaises(DomainError):
            calculate_arccos(float("nan"))

    def test_nan_domain_error_does_not_claim_convergence_failure(self):
        with self.assertRaises(DomainError) as context:
            calculate_arccos(float("nan"))
        message = str(context.exception)
        self.assertNotIn("converge", message)


if __name__ == "__main__":
    unittest.main()
