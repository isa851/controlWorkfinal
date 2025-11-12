import sqlite3
from contextlib import contextmanager

class DatabaseConnection:
    def __init__(self, db_name: str = "library.db"):
        self.db_name = db_name
        self._init_db()

    def _init_db(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS authors (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    biography TEXT
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS readers (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    ticket_number TEXT UNIQUE NOT NULL
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS books (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    genre TEXT NOT NULL,
                    author_id INTEGER,
                    is_borrowed BOOLEAN DEFAULT FALSE,
                    FOREIGN KEY (author_id) REFERENCES authors(id)
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS borrowings (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    book_id INTEGER,
                    reader_id INTEGER,
                    borrow_date TEXT,
                    FOREIGN KEY (book_id) REFERENCES books(id),
                    FOREIGN KEY (reader_id) REFERENCES readers(id)
                )
            """)
            cursor.execute("""
                CREATE VIEW IF NOT EXISTS borrowed_books_view AS
                SELECT b.title, a.name AS author_name, r.name AS reader_name, br.borrow_date
                FROM borrowings br
                JOIN books b ON br.book_id = b.id
                JOIN authors a ON b.author_id = a.id
                JOIN readers r ON br.reader_id = r.id
            """)
            conn.commit()

    @contextmanager
    def get_connection(self):
        conn = sqlite3.connect(self.db_name)
        try:
            yield conn
        finally:
            conn.close()