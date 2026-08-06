"""Unit tests for :mod:`exceptions`.

Covers each exception's type hierarchy, the attributes it stores, and
the content of its user-facing message.
"""

import unittest

from exceptions import ArccosError, ConvergenceError, DomainError

# Test method names are written to be self-describing (e.g.
# ``test_message_mentions_the_value_and_the_valid_range``), so a
# docstring on each one would only restate the name.
# pylint: disable=missing-function-docstring


class TestDomainError(unittest.TestCase):
    """Tests for ``DomainError``."""

    def test_is_an_arccos_error(self) -> None:
        self.assertIsInstance(DomainError(2.0), ArccosError)

    def test_stores_the_offending_value(self) -> None:
        error = DomainError(2.5)
        self.assertEqual(error.value, 2.5)

    def test_message_mentions_the_value_and_the_valid_range(self) -> None:
        message = str(DomainError(-3.0))
        self.assertIn("-3.0", message)
        self.assertIn("-1 <= x <= 1", message)


class TestConvergenceError(unittest.TestCase):
    """Tests for ``ConvergenceError``."""

    def test_is_an_arccos_error(self) -> None:
        self.assertIsInstance(
            ConvergenceError("custom_sqrt", 100), ArccosError
        )

    def test_stores_method_name_and_max_iterations(self) -> None:
        error = ConvergenceError("custom_atan", 50)
        self.assertEqual(error.method_name, "custom_atan")
        self.assertEqual(error.max_iterations, 50)

    def test_message_mentions_the_method_and_the_limit(self) -> None:
        message = str(ConvergenceError("custom_sqrt", 100))
        self.assertIn("custom_sqrt", message)
        self.assertIn("100", message)


if __name__ == "__main__":
    unittest.main()
