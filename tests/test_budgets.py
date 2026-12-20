import unittest
from decimal import Decimal

import budgets
import database
from tests.helpers import TempDatabaseTest


class GetStatusTests(unittest.TestCase):

    def test_under_80_percent_is_ok(self):
        self.assertEqual(budgets.get_status(Decimal("79.99"), Decimal("100")), "OK")

    def test_exactly_80_percent_warns(self):
        self.assertEqual(budgets.get_status(Decimal("80"), Decimal("100")),
                         "Warning: 80% used")

    def test_exactly_at_limit_warns_but_is_not_over(self):
        self.assertEqual(budgets.get_status(Decimal("100"), Decimal("100")),
                         "Warning: 80% used")

    def test_over_limit(self):
        self.assertEqual(budgets.get_status(Decimal("100.01"), Decimal("100")),
                         "OVER BUDGET!")


class TotalSpentTests(TempDatabaseTest):

    def test_adds_up_expenses_for_one_category(self):
        database.add_transaction("2026-12-01", "expense", "a", "Food", Decimal("10.10"), "BWP")
        database.add_transaction("2026-12-09", "expense", "b", "Food", Decimal("20.20"), "BWP")
        self.assertEqual(budgets.total_spent("2026-12", "Food", "BWP"), Decimal("30.30"))

    def test_nothing_spent_is_zero(self):
        self.assertEqual(budgets.total_spent("2026-12", "Food", "BWP"), Decimal("0.00"))
