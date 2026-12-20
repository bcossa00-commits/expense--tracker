import unittest
from decimal import Decimal

import reports


def row(date, t_type, category, amount):
    """A fake database row: a plain dict works because rows are read like dicts."""
    return {"date": date, "type": t_type, "category": category, "amount": amount}


class SummarizeTests(unittest.TestCase):

    def setUp(self):
        self.rows = [
            row("2026-12-01", "income", "Salary", "5000.00"),
            row("2026-12-02", "expense", "Rent", "2500.00"),
            row("2026-12-05", "expense", "Food", "300.25"),
            row("2026-12-06", "expense", "Food", "120.25"),
            row("2026-12-07", "expense", "Transport", "180.00"),
        ]

    def test_totals(self):
        s = reports.summarize(self.rows)
        self.assertEqual(s["income"], Decimal("5000.00"))
        self.assertEqual(s["expenses"], Decimal("3100.50"))
        self.assertEqual(s["left"], Decimal("1899.50"))

    def test_categories_are_grouped_and_sorted_biggest_first(self):
        s = reports.summarize(self.rows)
        self.assertEqual(list(s["by_category"]), ["Rent", "Food", "Transport"])
        self.assertEqual(s["by_category"]["Food"], Decimal("420.50"))

    def test_income_is_not_a_spending_category(self):
        self.assertNotIn("Salary", reports.summarize(self.rows)["by_category"])

    def test_empty_month(self):
        s = reports.summarize([])
        self.assertEqual(s["left"], Decimal("0"))
        self.assertEqual(s["by_category"], {})

    def test_decimal_avoids_float_error(self):
        # With floats, 0.1 + 0.2 == 0.30000000000000004
        s = reports.summarize([row("2026-12-01", "expense", "x", "0.10"),
                               row("2026-12-01", "expense", "x", "0.20")])
        self.assertEqual(s["expenses"], Decimal("0.30"))


class HelperTests(unittest.TestCase):

    def test_percent(self):
        self.assertEqual(reports.percent(Decimal("2500"), Decimal("3100.50")), Decimal("80.6"))

    def test_percent_of_zero_does_not_crash(self):
        self.assertEqual(reports.percent(Decimal("10"), Decimal("0")), Decimal("0.0"))

    def test_monthly_totals_groups_by_month_in_order(self):
        rows = [
            row("2026-12-01", "income", "Salary", "5000"),
            row("2026-11-15", "expense", "Rent", "2500"),
            row("2026-11-01", "income", "Salary", "4000"),
        ]
        totals = reports.monthly_totals(rows)
        self.assertEqual(list(totals), ["2026-11", "2026-12"])
        self.assertEqual(totals["2026-11"]["income"], Decimal("4000"))
        self.assertEqual(totals["2026-11"]["expenses"], Decimal("2500"))

    def test_bar_scales_to_biggest(self):
        self.assertEqual(reports.bar(Decimal("100"), Decimal("100")), "#" * reports.BAR_WIDTH)
        self.assertEqual(reports.bar(Decimal("50"), Decimal("100")), "#" * (reports.BAR_WIDTH // 2))
