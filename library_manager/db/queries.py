from datetime import datetime

class LibraryQueries:
    def __init__(self, db_connection):
        self.db = db_connection

    def add_author(self, name: str, email: str, biography: str):
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO authors (name, email, biography) VALUES (?, ?, ?)",
                (name, email, biography)
            )
            conn.commit()
            return cursor.lastrowid

    def add_reader(self, name: str, email: str, ticket_number: str):
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO readers (name, email, ticket_number) VALUES (?, ?, ?)",
                (name, email, ticket_number)
            )
            conn.commit()
            return cursor.lastrowid

    def add_book(self, title: str, genre: str, author_id: int):
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO books (title, genre, author_id) VALUES (?, ?, ?)",
                (title, genre, author_id)
            )
            conn.commit()
            return cursor.lastrowid

    def borrow_book(self, book_id: int, reader_id: int):
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE books SET is_borrowed = TRUE WHERE id = ?", (book_id,))
            cursor.execute(
                "INSERT INTO borrowings (book_id, reader_id, borrow_date) VALUES (?, ?, ?)",
                (book_id, reader_id, datetime.now().isoformat())
            )
            conn.commit()

    def return_book(self, book_id: int):
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE books SET is_borrowed = FALSE WHERE id = ?", (book_id,))
            cursor.execute("DELETE FROM borrowings WHERE book_id = ?", (book_id,))
            conn.commit()

    def get_books_by_genre(self, genre: str):
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM books WHERE genre = ?", (genre,))
            return cursor.fetchall()

    def get_authors_with_multiple_books(self):
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT a.name, COUNT(b.id) as book_count
                FROM authors a
                JOIN books b ON a.id = b.author_id
                GROUP BY a.id
                HAVING book_count > 3
            """)
            return cursor.fetchall()

    def get_borrowed_books_view(self):
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM borrowed_books_view")
            return cursor.fetchall()