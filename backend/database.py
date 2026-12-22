
import sqlite3
from pathlib import Path




BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

DATABASE_PATH = DATA_DIR / "notes.db"




def get_connection():
    connection = sqlite3.connect(
        DATABASE_PATH,
        timeout=10
    )

    connection.row_factory = sqlite3.Row

    # Enable foreign key support
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


# ========================================
# NOTES TABLE
# ========================================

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


# ========================================
# FEEDBACK TABLE
# ========================================

def create_feedback_table():
    connection = get_connection()

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS feedback (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                note_id INTEGER NOT NULL,
                feedback TEXT NOT NULL
                    CHECK(feedback IN ('positive', 'negative')),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY (note_id)
                REFERENCES notes(id)
                ON DELETE CASCADE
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




def insert_feedback(note_id, feedback):
    connection = get_connection()

    try:
        connection.execute(
            """
            INSERT INTO feedback (note_id, feedback)
            VALUES (?, ?)
            """,
            (note_id, feedback)
        )

        connection.commit()

    finally:
        connection.close()




def get_all_feedback():
    connection = get_connection()

    try:
        feedback = connection.execute(
            "SELECT * FROM feedback ORDER BY id DESC"
        ).fetchall()

        return [dict(item) for item in feedback]

    finally:
        connection.close()




if __name__ == "__main__":
    create_table()
    create_feedback_table()

    print("Database tables initialized successfully!")

    print("\nNotes:")
    for note in get_all_notes():
        print(note)

    print("\nFeedback:")
    for item in get_all_feedback():
        print(item)
