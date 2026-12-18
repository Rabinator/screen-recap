import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "screenrecap.db"


def get_connection():
    DB_PATH.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS window_sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            process_name TEXT NOT NULL,
            window_title TEXT,
            start_time TEXT NOT NULL,
            end_time TEXT NOT NULL,
            is_idle INTEGER NOT NULL DEFAULT 0
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS audio_sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            process_name TEXT NOT NULL,
            start_time TEXT NOT NULL,
            end_time TEXT NOT NULL
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS background_sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            process_name TEXT NOT NULL,
            start_time TEXT NOT NULL,
            end_time TEXT NOT NULL
        )
    """)
    return conn


def save_window_session(conn, process_name, window_title, start_time, end_time, is_idle):
    conn.execute(
        "INSERT INTO window_sessions (process_name, window_title, start_time, end_time, is_idle) VALUES (?, ?, ?, ?, ?)",
        (process_name, window_title, start_time.isoformat(), end_time.isoformat(), is_idle),
    )
    conn.commit()


def save_audio_session(conn, process_name, start_time, end_time):
    conn.execute(
        "INSERT INTO audio_sessions (process_name, start_time, end_time) VALUES (?, ?, ?)",
        (process_name, start_time.isoformat(), end_time.isoformat()),
    )
    conn.commit()


def save_background_session(conn, process_name, start_time, end_time):
    conn.execute(
        "INSERT INTO background_sessions (process_name, start_time, end_time) VALUES (?, ?, ?)",
        (process_name, start_time.isoformat(), end_time.isoformat()),
    )
    conn.commit()