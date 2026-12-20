from decimal import Decimal

import database
from tests.helpers import TempDatabaseTest


class TransactionTableTests(TempDatabaseTest):

    def test_add_and_read_back(self):
        database.add_transaction("2026-12-01", "expense", "Bread", "Food",
                                 Decimal("12.50"), "BWP")
        rows = database.get_all_transactions("BWP")
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["description"], "Bread")
        self.assertEqual(Decimal(rows[0]["amount"]), Decimal("12.50"))

    def test_amount_is_stored_exactly(self):
        # Stored as TEXT, so no float rounding errors creep in
        database.add_transaction("2026-12-01", "expense", "x", "Food",
                                 Decimal("0.10"), "BWP")
        self.assertEqual(database.get_all_transactions("BWP")[0]["amount"], "0.10")

    def test_update(self):
        database.add_transaction("2026-12-01", "expense", "Bread", "Food",
                                 Decimal("12.50"), "BWP")
        t_id = database.get_all_transactions("BWP")[0]["id"]
        database.update_transaction(t_id, Decimal("15.00"), "Groceries", "Bread loaf")
        t = database.get_transaction(t_id, "BWP")
        self.assertEqual(t["amount"], "15.00")
        self.assertEqual(t["category"], "Groceries")
        self.assertEqual(t["description"], "Bread loaf")

    def test_delete(self):
        database.add_transaction("2026-12-01", "expense", "Bread", "Food",
                                 Decimal("12.50"), "BWP")
        t_id = database.get_all_transactions("BWP")[0]["id"]
        database.delete_transaction(t_id)
        self.assertIsNone(database.get_transaction(t_id, "BWP"))

    def test_month_filter_and_currency_filter(self):
        database.add_transaction("2026-11-30", "expense", "a", "Food", Decimal("1"), "BWP")
        database.add_transaction("2026-12-01", "expense", "b", "Food", Decimal("2"), "BWP")
        database.add_transaction("2026-12-02", "expense", "c", "Food", Decimal("3"), "MZN")
        rows = database.get_month_transactions("2026-12", "BWP")
        self.assertEqual([r["description"] for r in rows], ["b"])

    def test_currencies_are_separate(self):
        database.add_transaction("2026-12-20", "expense", "BWP lunch", "Food", Decimal("50.00"), "BWP")
        database.add_transaction("2026-12-20", "expense", "MZN lunch", "Food", Decimal("500.00"), "MZN")
        self.assertEqual(len(database.get_all_transactions("BWP")), 1)
        mzn_id = database.get_all_transactions("MZN")[0]["id"]
        self.assertIsNone(database.get_transaction(mzn_id, "BWP"))


class BudgetTableTests(TempDatabaseTest):

    def test_set_budget_twice_updates_instead_of_duplicating(self):
        database.set_budget("2026-12", "Food", Decimal("500.00"), "BWP")
        database.set_budget("2026-12", "Food", Decimal("650.00"), "BWP")
        budgets = database.get_budgets("2026-12", "BWP")
        self.assertEqual(len(budgets), 1)
        self.assertEqual(budgets[0]["amount"], "650.00")

    def test_get_expenses_ignores_income_and_other_categories(self):
        database.add_transaction("2026-12-01", "expense", "a", "Food", Decimal("10"), "BWP")
        database.add_transaction("2026-12-01", "income", "b", "Food", Decimal("99"), "BWP")
        database.add_transaction("2026-12-01", "expense", "c", "Rent", Decimal("99"), "BWP")
        rows = database.get_expenses("2026-12", "Food", "BWP")
        self.assertEqual([r["amount"] for r in rows], ["10"])
