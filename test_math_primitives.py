"""Unit tests for :mod:`math_primitives`.

Organized by target (``custom_sqrt``, ``custom_atan``, ``PI``) and,
within each ``TestCase``, by the kind of input under test: valid,
boundary, near-boundary, invalid, precision, and exception handling.

Reference values come from Python's built-in ``math`` module, used
here purely as a trusted oracle to verify the from-scratch
implementation under test -- the implementation itself never imports
``math``, ``numpy``, or ``scipy``.
"""

import math
import unittest

from exceptions import ConvergenceError
from math_primitives import PI, custom_atan, custom_sqrt

# Test method names are written to be self-describing (e.g.
# ``test_value_just_below_upper_boundary``), so a docstring on each
# one would only restate the name.
# pylint: disable=missing-function-docstring


class TestCustomSqrt(unittest.TestCase):
    """Tests for ``custom_sqrt``."""

    # --- Valid inputs ----------------------------------------------

    def test_perfect_square(self) -> None:
        self.assertAlmostEqual(custom_sqrt(4.0), 2.0, places=9)

    def test_non_perfect_square(self) -> None:
        self.assertAlmostEqual(custom_sqrt(2.0), math.sqrt(2.0), places=9)

    def test_fractional_value(self) -> None:
        self.assertAlmostEqual(custom_sqrt(0.25), 0.5, places=9)

    def test_large_value(self) -> None:
        self.assertAlmostEqual(
            custom_sqrt(123456.789), math.sqrt(123456.789), places=9
        )

    # --- Boundary values ---------------------------------------------

    def test_zero_returns_zero_exactly(self) -> None:
        self.assertEqual(custom_sqrt(0.0), 0.0)

    def test_one_returns_one(self) -> None:
        self.assertAlmostEqual(custom_sqrt(1.0), 1.0, places=9)

    # --- Values near boundary values -----------------------------------

    def test_value_just_above_zero(self) -> None:
        value = 1e-10
        self.assertAlmostEqual(
            custom_sqrt(value), math.sqrt(value), places=9
        )

    def test_value_just_below_one(self) -> None:
        value = 1 - 1e-9
        self.assertAlmostEqual(
            custom_sqrt(value), math.sqrt(value), places=9
        )

    # --- Invalid inputs ------------------------------------------------

    def test_negative_value_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            custom_sqrt(-1.0)

    def test_negative_value_error_message(self) -> None:
        with self.assertRaises(ValueError) as context:
            custom_sqrt(-0.5)
        self.assertIn("non-negative", str(context.exception))

    # --- Precision verification ----------------------------------------

    def test_precision_across_a_range_of_values(self) -> None:
        for value in (0.01, 0.5, 1.0, 2.0, 10.0, 1000.0, 1e6):
            with self.subTest(value=value):
                self.assertAlmostEqual(
                    custom_sqrt(value), math.sqrt(value), places=9
                )

    def test_tighter_tolerance_yields_tighter_or_equal_precision(self):
        loose_error = abs(custom_sqrt(2.0, tolerance=1e-3) - math.sqrt(2.0))
        tight_error = abs(custom_sqrt(2.0, tolerance=1e-12) - math.sqrt(2.0))
        self.assertLessEqual(tight_error, loose_error)

    # --- Exception handling ---------------------------------------------

    def test_raises_convergence_error_when_iterations_exhausted(self):
        with self.assertRaises(ConvergenceError):
            custom_sqrt(2.0, max_iterations=0)

    def test_convergence_error_reports_method_name(self) -> None:
        with self.assertRaises(ConvergenceError) as context:
            custom_sqrt(2.0, max_iterations=0)
        self.assertEqual(context.exception.method_name, "custom_sqrt")
        self.assertEqual(context.exception.max_iterations, 0)


class TestCustomAtan(unittest.TestCase):
    """Tests for ``custom_atan``."""

    # --- Valid inputs ----------------------------------------------

    def test_positive_value_less_than_one(self) -> None:
        self.assertAlmostEqual(custom_atan(0.5), math.atan(0.5), places=9)

    def test_negative_value_less_than_one(self) -> None:
        self.assertAlmostEqual(custom_atan(-0.5), math.atan(-0.5), places=9)

    def test_value_greater_than_one(self) -> None:
        self.assertAlmostEqual(custom_atan(5.0), math.atan(5.0), places=9)

    def test_value_less_than_negative_one(self) -> None:
        self.assertAlmostEqual(custom_atan(-5.0), math.atan(-5.0), places=9)

    def test_large_magnitude(self) -> None:
        self.assertAlmostEqual(custom_atan(1e6), math.atan(1e6), places=9)

    # --- Boundary values ---------------------------------------------

    def test_zero_returns_zero_exactly(self) -> None:
        self.assertEqual(custom_atan(0.0), 0.0)

    def test_one_matches_pi_over_four(self) -> None:
        self.assertAlmostEqual(custom_atan(1.0), math.pi / 4, places=9)

    def test_negative_one_matches_negative_pi_over_four(self) -> None:
        self.assertAlmostEqual(custom_atan(-1.0), -math.pi / 4, places=9)

    # --- Values near boundary values -----------------------------------

    def test_value_just_above_one(self) -> None:
        value = 1 + 1e-9
        self.assertAlmostEqual(
            custom_atan(value), math.atan(value), places=9
        )

    def test_value_just_below_one(self) -> None:
        value = 1 - 1e-9
        self.assertAlmostEqual(
            custom_atan(value), math.atan(value), places=9
        )

    def test_value_just_above_zero(self) -> None:
        value = 1e-10
        self.assertAlmostEqual(
            custom_atan(value), math.atan(value), places=9
        )

    # --- Correctness property: atan is an odd function ------------------

    def test_is_an_odd_function(self) -> None:
        for value in (0.3, 1.0, 7.5):
            with self.subTest(value=value):
                self.assertAlmostEqual(
                    custom_atan(-value), -custom_atan(value), places=12
                )

    # --- Precision verification ----------------------------------------

    def test_precision_across_a_range_of_values(self) -> None:
        values = (-100.0, -5.0, -1.0, -0.1, 0.1, 1.0, 5.0, 100.0)
        for value in values:
            with self.subTest(value=value):
                self.assertAlmostEqual(
                    custom_atan(value), math.atan(value), places=9
                )

    # --- Exception handling ---------------------------------------------

    def test_raises_convergence_error_when_iterations_exhausted(self):
        with self.assertRaises(ConvergenceError):
            custom_atan(0.5, max_iterations=0)


class TestPi(unittest.TestCase):
    """Tests for the module-level ``PI`` constant."""

    def test_matches_math_pi(self) -> None:
        self.assertAlmostEqual(PI, math.pi, places=9)


if __name__ == "__main__":
    unittest.main()
