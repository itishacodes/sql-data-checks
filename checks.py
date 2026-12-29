"""Runs data quality checks on a SQLite database. Each query returns the bad rows."""
import pathlib
import sqlite3
import sys

CHECKS = {
    "duplicate_emails": """
        SELECT LOWER(email), COUNT(*) FROM customers
        WHERE email IS NOT NULL GROUP BY LOWER(email) HAVING COUNT(*) > 1""",
    "missing_customer_details": """
        SELECT id FROM customers
        WHERE email IS NULL OR TRIM(email) = '' OR name IS NULL OR TRIM(name) = '' ORDER BY id""",
    "orphan_orders": """
        SELECT o.id, o.customer_id FROM orders o
        LEFT JOIN customers c ON c.id = o.customer_id WHERE c.id IS NULL""",
    "invalid_amounts": """
        SELECT id, amount FROM orders WHERE amount IS NULL OR amount <= 0 ORDER BY id""",
    "unknown_status": """
        SELECT id, status FROM orders
        WHERE status IS NULL OR status NOT IN ('paid', 'pending', 'cancelled')""",
}


def load_sample():
    db = sqlite3.connect(":memory:")
    db.executescript(pathlib.Path(__file__).with_name("schema.sql").read_text())
    return db


def run(db):
    return {name: db.execute(sql).fetchall() for name, sql in CHECKS.items()}


if __name__ == "__main__":
    if len(sys.argv) > 1:
        db = sqlite3.connect(pathlib.Path(sys.argv[1]).resolve().as_uri() + "?mode=ro", uri=True)
    else:
        db = load_sample()
    results = run(db)
    for name, rows in results.items():
        print(f"{'FAIL' if rows else 'PASS'} {name}: {len(rows)}")
        for row in rows:
            print("     ", row)
    sys.exit(1 if any(results.values()) else 0)
