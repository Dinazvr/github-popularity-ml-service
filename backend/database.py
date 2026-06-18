import sqlite3
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS training_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            model_name TEXT,
            accuracy REAL,
            rows_count INTEGER,
            created_at TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_training_result(model_name, accuracy, rows_count):
    init_db()

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO training_results (model_name, accuracy, rows_count, created_at)
        VALUES (?, ?, ?, ?)
    """, (
        model_name,
        accuracy,
        rows_count,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()


def get_training_results():
    init_db()

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
        SELECT id, model_name, accuracy, rows_count, created_at
        FROM training_results
        ORDER BY id DESC
    """)

    rows = cur.fetchall()
    conn.close()

    results = []

    for row in rows:
        results.append({
            "id": row[0],
            "model_name": row[1],
            "accuracy": row[2],
            "rows_count": row[3],
            "created_at": row[4]
        })

    return results