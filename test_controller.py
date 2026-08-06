"""Unit tests for :mod:`controller`.

Organized by the kind of input under test: valid, boundary,
near-boundary, invalid, out-of-domain, precision, and exception
handling -- the last of which, for ``submit``, means confirming that
nothing ever escapes as a raised exception, since every failure is
converted into a :class:`~controller.CalculationResult` instead.
"""

import math
import unittest

from controller import ArccosController

# Test method names are written to be self-describing (e.g.
# ``test_value_just_inside_upper_boundary_succeeds``), so a docstring
# on each one would only restate the name.
# pylint: disable=missing-function-docstring


class TestArccosControllerSubmit(unittest.TestCase):
    """Tests for ``ArccosController.submit``."""

    def setUp(self) -> None:
        self.controller = ArccosController()

    # --- Valid inputs ----------------------------------------------

    def test_valid_number_succeeds(self) -> None:
        result = self.controller.submit("0.5")
        self.assertTrue(result.success)
        self.assertEqual(result.display_text, "1.047198 radians")

    def test_valid_number_with_surrounding_whitespace(self) -> None:
        result = self.controller.submit("  0.5  ")
        self.assertTrue(result.success)

    def test_valid_negative_number(self) -> None:
        result = self.controller.submit("-0.5")
        self.assertTrue(result.success)

    def test_status_text_reports_the_input(self) -> None:
        result = self.controller.submit("0.5")
        self.assertIn("0.5", result.status_text)

    # --- Boundary values ---------------------------------------------

    def test_upper_boundary_succeeds(self) -> None:
        result = self.controller.submit("1")
        self.assertTrue(result.success)
        self.assertEqual(result.display_text, "0.000000 radians")

    def test_lower_boundary_succeeds(self) -> None:
        result = self.controller.submit("-1")
        self.assertTrue(result.success)
        self.assertEqual(result.display_text, f"{math.pi:.6f} radians")

    # --- Values near boundary values -----------------------------------

    def test_value_just_inside_upper_boundary_succeeds(self) -> None:
        result = self.controller.submit("0.999999999")
        self.assertTrue(result.success)

    def test_value_just_inside_lower_boundary_succeeds(self) -> None:
        result = self.controller.submit("-0.999999999")
        self.assertTrue(result.success)

    # --- Invalid inputs ------------------------------------------------

    def test_blank_input_fails(self) -> None:
        result = self.controller.submit("")
        self.assertFalse(result.success)
        self.assertEqual(result.display_text, "")

    def test_whitespace_only_input_fails(self) -> None:
        result = self.controller.submit("   ")
        self.assertFalse(result.success)

    def test_non_numeric_input_fails(self) -> None:
        result = self.controller.submit("abc")
        self.assertFalse(result.success)
        self.assertIn("abc", result.status_text)

    def test_non_numeric_input_message_is_user_friendly(self) -> None:
        result = self.controller.submit("abc")
        self.assertIn("not a valid number", result.status_text)

    # --- Out-of-domain inputs -------------------------------------------

    def test_value_above_upper_boundary_fails(self) -> None:
        result = self.controller.submit("1.5")
        self.assertFalse(result.success)
        self.assertIn("-1 <= x <= 1", result.status_text)

    def test_value_below_lower_boundary_fails(self) -> None:
        result = self.controller.submit("-1.5")
        self.assertFalse(result.success)

    # --- Precision verification ------------------------------------------

    def test_display_text_is_rounded_to_six_decimal_places(self) -> None:
        result = self.controller.submit("0.5")
        radians_text = result.display_text.removesuffix(" radians")
        self.assertEqual(len(radians_text.split(".")[1]), 6)

    # --- Exception handling: submit never raises --------------------------

    def test_submit_never_raises_for_any_string(self) -> None:
        # Includes malformed, blank, out-of-domain, and pathological
        # numeric text (values that parse to NaN/Infinity), since
        # submit's contract is to always return a CalculationResult.
        raw_inputs = (
            "",
            "   ",
            "abc",
            "1",
            "-1",
            "0.5",
            "999",
            "-999",
            "nan",
            "inf",
            "-inf",
            "1e400",
            "-1e400",
        )
        for raw_input in raw_inputs:
            with self.subTest(raw_input=raw_input):
                try:
                    self.controller.submit(raw_input)
                # pylint: disable-next=broad-exception-caught
                except Exception as error:
                    self.fail(
                        f"submit({raw_input!r}) raised "
                        f"{type(error).__name__}: {error}"
                    )


if __name__ == "__main__":
    unittest.main()
