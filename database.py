import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("events.db")

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    db = get_db()
    db.execute("""
        CREATE TABLE IF NOT EXISTS venues(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            capacity INTEGER NOT NULL CHECK(capacity > 0)
        )
    """)
    db.execute("""
        CREATE TABLE IF NOT EXISTS events(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            event_date TEXT NOT NULL,
            start_time TEXT NOT NULL,
            end_time TEXT NOT NULL,
            attendees INTEGER NOT NULL CHECK(attendees > 0),
            priority INTEGER NOT NULL DEFAULT 1,
            venue_id INTEGER,
            scheduled INTEGER NOT NULL DEFAULT 0,
            FOREIGN KEY(venue_id) REFERENCES venues(id)
        )
    """)
    db.commit()
    db.close()
