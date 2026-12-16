import sqlite3
from pathlib import Path
from contextlib import closing

PROJECT_DIR = Path(__file__).resolve().parent
DATABASE_PATH = PROJECT_DIR / "chat_history.db"


class SessionManager:
    def __init__(self):
        self.database_path = DATABASE_PATH
        self._initialize_database()

    def _initialize_database(self) -> None:
        with sqlite3.connect(self.database_path) as connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id TEXT NOT NULL,
                    role TEXT NOT NULL CHECK(role IN ('user', 'assistant')),
                    content TEXT NOT NULL,
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                )
            """)

            connection.execute("""
                CREATE INDEX IF NOT EXISTS idx_messages_session
                ON messages (session_id, id)
            """)

    def save_exchange(
            self,
            session_id: str,
            user_message: str,
            assistant_message: str
    ) -> None:
        with closing(sqlite3.connect(self.database_path)) as connection:
            with connection:
                connection.executemany("""
                    INSERT INTO messages (session_id, role, content)
                    VALUES (?, ?, ?)
                """, [
                    (session_id, "user", user_message),
                    (session_id, "assistant", assistant_message)
                ])

    def get_history(self, session_id: str) -> list[dict[str, str]]:
        with closing(sqlite3.connect(self.database_path)) as connection:
            cursor = connection.execute("""
                SELECT role, content
                FROM messages
                WHERE session_id = ?
                ORDER BY id ASC
            """, (session_id,))

            rows = cursor.fetchall()

        return [
            {"role": role, "content": content}
            for role, content in rows
        ]

    def clear_history(self, session_id: str) -> None:
        with closing(sqlite3.connect(self.database_path)) as connection:
            with connection:
                connection.execute("""
                    DELETE FROM messages
                    WHERE session_id = ?
                """, (session_id,))
