import sqlite3

DB_FILE = "expenses.db"

def get_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row  # rows behave like dicts
    return conn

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

def add_transaction(date, t_type, description, category, amount, currency):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO transactions (date, type, description, category, amount, currency) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (date, t_type, description, category, str(amount), currency),
        )

def get_all_transactions():
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM transactions ORDER BY date").fetchall()
    return rows

def get_transaction(t_id):
    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM transactions WHERE id = ?", (t_id,)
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