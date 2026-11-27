import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "memory.db"


def initialize_db():
    with sqlite3.connect(DB_PATH) as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT NOT NULL,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS memories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                content TEXT NOT NULL,
                category TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_message(session_id: str, role: str, content: str):
    with sqlite3.connect(DB_PATH) as connection:
        connection.execute(
            """
            INSERT INTO messages (session_id, role, content)
            VALUES (?, ?, ?)
            """,
            (session_id, role, content)
        )


def save_memory(content: str, category: str):
    with sqlite3.connect(DB_PATH) as connection:

        cursor = connection.execute(
            """
            SELECT id FROM memories
            WHERE LOWER(content) = LOWER(?)
            AND category = ?
            LIMIT 1
            """,
            (content.strip(), category)
        )

        existing_memory = cursor.fetchone()

        if existing_memory:
            print(f"Memory already exists: {content}")
            return

        connection.execute(
            """
            INSERT INTO memories (content, category)
            VALUES (?, ?)
            """,
            (content.strip(), category)
        )


def load_messages(session_id: str):
    with sqlite3.connect(DB_PATH) as connection:
        cursor = connection.execute(
            """
            SELECT role, content
            FROM messages
            WHERE session_id = ?
            ORDER BY id ASC
            """,
            (session_id,)
        )

        return cursor.fetchall()


# ADD THIS FUNCTION AT THE BOTTOM
def retrieve_memories(category: str = None, limit: int = 10):

    with sqlite3.connect(DB_PATH) as connection:

        if category:
            cursor = connection.execute(
                """
                SELECT id, content, category, created_at
                FROM memories
                WHERE category = ?
                ORDER BY id DESC
                LIMIT ?
                """,
                (category, limit)
            )

        else:
            cursor = connection.execute(
                """
                SELECT id, content, category, created_at
                FROM memories
                ORDER BY id DESC
                LIMIT ?
                """,
                (limit,)
            )

        return cursor.fetchall()