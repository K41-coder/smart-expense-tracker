import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("expenses.db")

def get_db():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def init_db():
    with get_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                kind TEXT NOT NULL CHECK(kind IN ('income','expense')),
                category TEXT NOT NULL DEFAULT 'Other',
                amount REAL NOT NULL CHECK(amount > 0),
                transaction_date TEXT NOT NULL,
                note TEXT DEFAULT ''
            )
        """)
