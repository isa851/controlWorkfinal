class Book:
    def __init__(self, title: str, genre: str, author_id: int, is_borrowed: bool = False):
        self._title = title
        self._genre = genre
        self._author_id = author_id
        self._is_borrowed = is_borrowed

    @property
    def title(self):
        return self._title

    @property
    def is_borrowed(self):
        return self._is_borrowed

    @is_borrowed.setter
    def is_borrowed(self, value: bool):
        self._is_borrowed = value

    def __str__(self):
        return f"Book: {self._title}, Genre: {self._genre}, Author ID: {self._author_id}, Borrowed: {self._is_borrowed}"

    def __repr__(self):
        return f"Book(title={self._title}, genre={self._genre}, author_id={self._author_id}, is_borrowed={self._is_borrowed})"

    @staticmethod
    def validate_genre(genre: str) -> bool:
        valid_genres = ["Fiction", "Non-fiction", "Fantasy", "Sci-Fi", "Biography"]
        return genre in valid_genres