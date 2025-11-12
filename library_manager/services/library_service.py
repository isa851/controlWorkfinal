from models.people import Author, Reader, PremiumReader
from models.book import Book
from db.queries import LibraryQueries

class LibraryService:
    def __init__(self, db_connection):
        self.queries = LibraryQueries(db_connection)

    def add_author(self, name: str, email: str, biography: str):
        author = Author(name, email, biography)
        return self.queries.add_author(author.name, author._email, author._biography)

    def add_reader(self, name: str, email: str, ticket_number: str, is_premium: bool = False, premium_level: str = None):
        if is_premium:
            reader = PremiumReader(name, email, ticket_number, premium_level)
        else:
            reader = Reader(name, email, ticket_number)
        return self.queries.add_reader(reader.name, reader._email, reader._ticket_number)

    def add_book(self, title: str, genre: str, author_id: int):
        if not Book.validate_genre(genre):
            raise ValueError("Invalid genre")
        return self.queries.add_book(title, genre, author_id)

    def borrow_book(self, book_id: int, reader_id: int):
        self.queries.borrow_book(book_id, reader_id)

    def return_book(self, book_id: int):
        self.queries.return_book(book_id)

    def get_books_by_genre(self, genre: str):
        return self.queries.get_books_by_genre(genre)

    def get_authors_with_multiple_books(self):
        return self.queries.get_authors_with_multiple_books()

    def get_borrowed_books(self):
        return self.queries.get_borrowed_books_view()