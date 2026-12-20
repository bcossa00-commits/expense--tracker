import sqlite3
from contextlib import contextmanager

DB_FILE = "expenses.db"


@contextmanager
def get_connection():
    """Open the database, commit when the block ends, and always close it.

    Note: sqlite3's own "with conn:" only commits or rolls back; it does NOT
    close the connection. Leaving connections open locks the file on Windows.
    """
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row  # rows behave like dicts
    try:
        with conn:  # commit on success, roll back on error
            yield conn
    finally:
        conn.close()


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                type TEXT NOT NULL,
                description TEXT NOT NULL,
                category TEXT NOT NULL,
                amount TEXT NOT NULL,
                currency TEXT NOT NULL
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS budgets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                month TEXT NOT NULL,
                category TEXT NOT NULL,
                amount TEXT NOT NULL,
                currency TEXT NOT NULL,
                UNIQUE (month, category, currency)
            )
        """)


# ---------- Transactions ----------

def add_transaction(date, t_type, description, category, amount, currency):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO transactions (date, type, description, category, amount, currency) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (date, t_type, description, category, str(amount), currency),
        )


def get_all_transactions(currency):
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT * FROM transactions WHERE currency = ? ORDER BY date",
            (currency,),
        ).fetchall()
    return rows


def get_transaction(transaction_id, currency):
    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM transactions WHERE id = ? AND currency = ?",
            (transaction_id, currency),
        ).fetchone()


def update_transaction(t_id, amount, category, description):
    with get_connection() as conn:
        conn.execute(
            "UPDATE transactions SET amount = ?, category = ?, description = ? WHERE id = ?",
            (str(amount), category, description, t_id),
        )


def delete_transaction(t_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM transactions WHERE id = ?", (t_id,))


# ---------- Budgets ----------

def set_budget(month, category, amount, currency):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO budgets (month, category, amount, currency) VALUES (?, ?, ?, ?) "
            "ON CONFLICT (month, category, currency) DO UPDATE SET amount = excluded.amount",
            (month, category, str(amount), currency),
        )


def get_budgets(month, currency):
    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM budgets WHERE month = ? AND currency = ? ORDER BY category",
            (month, currency),
        ).fetchall()


def get_expenses(month, category, currency):
    with get_connection() as conn:
        return conn.execute(
            "SELECT amount FROM transactions WHERE type = 'expense' "
            "AND date LIKE ? AND category = ? AND currency = ?",
            (month + "%", category, currency),
        ).fetchall()


# ---------- Reports ----------

def get_month_transactions(month, currency):
    """All transactions in one month (month is 'YYYY-MM')."""
    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM transactions WHERE date LIKE ? AND currency = ? ORDER BY date",
            (month + "%", currency),
        ).fetchall()


def get_currency_transactions(currency):
    """Every transaction in one currency, oldest first."""
    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM transactions WHERE currency = ? ORDER BY date",
            (currency,),
        ).fetchall()