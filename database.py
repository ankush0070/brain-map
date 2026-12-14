import sqlite3
from pathlib import Path
from datetime import datetime

DB_PATH = Path(__file__).parent / "data" / "notes.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def initialize_database():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT DEFAULT '',
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
        """)

def create_note(title="Untitled", content=""):
    now = datetime.now().isoformat(timespec="seconds")

    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO notes (title, content, created_at, updated_at)
            VALUES (?, ?, ?, ?)
            """,
            (title, content, now, now)
        )

        return cursor.lastrowid

def get_all_notes():
    with get_connection() as connection:
        cursor = connection.execute(
            """
            SELECT id, title, content, created_at, updated_at
            FROM notes
            ORDER BY updated_at DESC
            """
        )

        return cursor.fetchall()

def update_note(note_id, title, content):
    now = datetime.now().isoformat(timespec="seconds")

    with get_connection() as connection:
        connection.execute(
            """
            UPDATE notes
            SET title = ?, content = ?, updated_at = ?
            WHERE id = ?
            """,
            (title, content, now, note_id)
        )

def delete_note(note_id):
    with get_connection() as connection:
        connection.execute(
            "DELETE FROM notes WHERE id = ?",
            (note_id,)
        )

def clear_notes():
    with get_connection() as connection:
        cursor = connection.execute("DELETE FROM notes")
        return cursor.rowcount

