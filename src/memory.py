import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / 'memory.db'

def initialize_db():
    with sqlite3.connect(DB_PATH) as connection:
        connection.execute('''
        CREATE TABLE IF NOT EXISTS messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        session_id TEXT NOT NULL,
        role TEXT NOT NULL,
        content TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
        '''    )

def save_message(session_id: str, role: str, content: str):
    with sqlite3.connect(DB_PATH) as connection:
        connection.execute(
        '''
        INSERT INTO messages (session_id, role, content)
            VALUES (?, ?, ?)
            ''',
        (session_id, role, content))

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