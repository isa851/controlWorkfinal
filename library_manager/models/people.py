from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, name: str, email: str):
        self._name = name
        self._email = email

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value

    @abstractmethod
    def __str__(self):
        pass

    def __repr__(self):
        return f"{self.__class__.__name__}(name={self._name}, email={self._email})"

    def __eq__(self, other):
        if isinstance(other, Person):
            return self._email == other._email
        return False

class Author(Person):
    def __init__(self, name: str, email: str, biography: str):
        super().__init__(name, email)
        self._biography = biography

    def __str__(self):
        return f"Author: {self._name}, Email: {self._email}, Bio: {self._biography}"

class Reader(Person):
    def __init__(self, name: str, email: str, ticket_number: str):
        super().__init__(name, email)
        self._ticket_number = ticket_number

    def __str__(self):
        return f"Reader: {self._name}, Email: {self._email}, Ticket: {self._ticket_number}"

class PremiumReader(Reader):
    def __init__(self, name: str, email: str, ticket_number: str, premium_level: str):
        super().__init__(name, email, ticket_number)
        self._premium_level = premium_level

    def __str__(self):
        return f"PremiumReader: {self._name}, Email: {self._email}, Ticket: {self._ticket_number}, Level: {self._premium_level}"