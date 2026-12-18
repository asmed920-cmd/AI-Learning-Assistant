
import sqlite3
from pathlib import Path

# Database location
BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = BASE_DIR / "data" / "notes.db"


def get_connection():
    connection = sqlite3.connect(
        DATABASE_PATH,
        timeout=10
    )

    connection.row_factory = sqlite3.Row

    return connection


def create_table():
    connection = get_connection()

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                category TEXT NOT NULL
            )
        """)

        connection.commit()

    finally:
        connection.close()


def insert_note(title, content, category):
    connection = get_connection()

    try:
        connection.execute(
            """
            INSERT INTO notes (title, content, category)
            VALUES (?, ?, ?)
            """,
            (title, content, category)
        )

        connection.commit()

    finally:
        connection.close()


def get_all_notes():
    connection = get_connection()

    try:
        notes = connection.execute(
            "SELECT * FROM notes"
        ).fetchall()

        return [dict(note) for note in notes]

    finally:
        connection.close()



def delete_note(note_id):
    connection = get_connection()

    try:
        cursor = connection.execute(
            "DELETE FROM notes WHERE id = ?",
            (note_id,)
        )

        connection.commit()

        return cursor.rowcount > 0

    finally:
        connection.close()



def update_note(note_id, title, content, category):
    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            UPDATE notes
            SET title = ?, content = ?, category = ?
            WHERE id = ?
            """,
            (title, content, category, note_id)
        )

        connection.commit()

        return cursor.rowcount > 0

    finally:
        connection.close()

def get_note_by_id(note_id):
    connection = get_connection()

    try:
        note = connection.execute(
            "SELECT * FROM notes WHERE id = ?",
            (note_id,)
        ).fetchone()

        return dict(note) if note else None

    finally:
        connection.close()

if __name__ == "__main__":
    create_table()

    notes = get_all_notes()

    for note in notes:
        print(note)
