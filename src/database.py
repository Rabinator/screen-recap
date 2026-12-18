import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "screenrecap.db"


def get_connection():
    DB_PATH.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            process_name TEXT NOT NULL,
            window_title TEXT,
            start_time TEXT NOT NULL,
            end_time TEXT NOT NULL
        )
    """)
    return conn


def save_session(conn, process_name, window_title, start_time, end_time):
    conn.execute(
        "INSERT INTO sessions (process_name, window_title, start_time, end_time) VALUES (?, ?, ?, ?)",
        (process_name, window_title, start_time.isoformat(), end_time.isoformat()),
    )
    conn.commit()