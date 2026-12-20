# Expense Tracker

A command-line app for tracking personal income, expenses and monthly budgets in
**Botswana Pula (BWP)** or **Mozambican Metical (MZN)**. Built with Python and SQLite,
using only the standard library.

## Features

- Record income and expenses, then view, edit or delete them
- Data is saved in a local SQLite database (`expenses.db`), so nothing is lost when you close the app
- Set a monthly budget per category and see how much is left
  - **Warning** at 80% of a budget, **OVER BUDGET!** when it is exceeded
- Monthly report: income, expenses, money left, all-time balance, and spending per
  category with percentages and a text bar chart
- Monthly trend: income, expenses and money left for every month
- Money is handled with `Decimal`, never `float`, so totals are exact to the cent

## Example

```
--- Report for 2026-12 (BWP) ---
Income:             BWP    5000.00
Expenses:           BWP    3100.50
Left this month:    BWP    1899.50
Balance (all time): BWP    3399.50

Where the money went:
  Rent            2500.00  80.6%  ####################
  Food             420.50  13.6%  ###
  Transport        180.00   5.8%  #

Biggest spending: Rent (80.6%)
You spent 62.0% of your income.
```

## Getting started

Requires Python 3.10 or newer. No packages to install.

```powershell
git clone https://github.com/bcossa00-commits/expense--tracker.git
cd expense--tracker
python -m venv .venv
.venv\Scripts\Activate.ps1
python main.py
```

Pick a currency, then choose from the menu:

```
=== Expense Tracker ===
1. Add transaction
2. View transactions
3. Edit transaction
4. Delete transaction
5. Set budget
6. View budget status
7. Monthly report
8. Monthly trend
9. Exit
```

## Running the tests

```powershell
python -m unittest -v
```

The tests use a temporary database, so they never touch your real `expenses.db`.

## Project structure

| File | What it does |
| --- | --- |
| `main.py` | Starts the app, asks for the currency, shows the menu |
| `transactions.py` | Add, view, edit and delete transactions; input validation |
| `budgets.py` | Set monthly budgets and check spending against them |
| `reports.py` | Monthly report and monthly trend calculations |
| `database.py` | All SQLite code: tables, queries, saving and loading |
| `tests/` | Automated tests (`unittest`) |

## Database

Two tables. Amounts are stored as `TEXT` and read back as `Decimal` to keep them exact.

- `transactions`: id, date, type (`income` / `expense`), description, category, amount, currency
- `budgets`: id, month (`YYYY-MM`), category, amount, currency, unique per month + category + currency

## Roadmap

- [x] Stage 1: project setup and menu
- [x] Stage 2: transaction CRUD
- [x] Stage 3: SQLite storage
- [x] Stage 4: monthly budgets
- [x] Stage 5: reports and analytics
- [x] Stage 6: tests and documentation
- [ ] Next: a Django web version
