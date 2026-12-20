import io
import unittest
from contextlib import redirect_stdout
from decimal import Decimal
from unittest.mock import patch

import transactions


class AskAmountTests(unittest.TestCase):
    """ask_amount() reads from input(); we fake the typing with patch."""

    def ask(self, *typed):
        with patch("builtins.input", side_effect=typed), redirect_stdout(io.StringIO()):
            return transactions.ask_amount()

    def test_valid_amount_is_rounded_to_cents(self):
        self.assertEqual(self.ask("85.5"), Decimal("85.50"))

    def test_text_is_rejected_then_asks_again(self):
        self.assertEqual(self.ask("abc", "10"), Decimal("10.00"))

    def test_zero_and_negative_are_rejected(self):
        self.assertEqual(self.ask("0", "-5", "7.25"), Decimal("7.25"))


class AskTypeTests(unittest.TestCase):

    def test_income_and_expense(self):
        with patch("builtins.input", side_effect=["x", "I"]), redirect_stdout(io.StringIO()):
            self.assertEqual(transactions.ask_type(), "income")
        with patch("builtins.input", side_effect=["e"]):
            self.assertEqual(transactions.ask_type(), "expense")
