from db.connection import DatabaseConnection
from services.library_service import LibraryService

def display_menu():
    print("Library Manager Pro")
    print("1. Добавить книгу")
    print("2. Добавить автора")
    print("3. Добавить читателя")
    print("4. Выдать книгу")
    print("5. Вернуть книгу")
    print("6. Показать все книги")
    print("7. Аналитика по жанрам")
    print("0. Выход")

def main():
    db = DatabaseConnection()
    service = LibraryService(db)

    while True:
        display_menu()
        choice = input("Выберите пункт меню: ")

        if choice == "1":
            title = input("Название книги: ")
            genre = input("Жанр: ")
            author_id = int(input("ID автора: "))
            service.add_book(title, genre, author_id)
            print("Книга успешно добавлена.")

        elif choice == "2":
            name = input("Имя автора: ")
            email = input("Email автора: ")
            biography = input("Биография: ")
            service.add_author(name, email, biography)
            print("Автор успешно добавлен.")

        elif choice == "3":
            name = input("Имя читателя: ")
            email = input("Email читателя: ")
            ticket = input("Номер читательского билета: ")
            is_premium = input("Премиум-читатель? (д/н): ").lower() == 'д'
            premium_level = input("Уровень премиум (если есть): ") if is_premium else None
            service.add_reader(name, email, ticket, is_premium, premium_level)
            print("Читатель успешно добавлен.")

        elif choice == "4":
            book_id = int(input("ID книги: "))
            reader_id = int(input("ID читателя: "))
            service.borrow_book(book_id, reader_id)
            print("Книга выдана читателю.")

        elif choice == "5":
            book_id = int(input("ID книги: "))
            service.return_book(book_id)
            print("Книга возвращена в библиотеку.")

        elif choice == "6":
            books = service.get_all_books()
            print("Все книги:")
            for book in books:
                print(f"- {book}")

        elif choice == "7":
            analytics = service.get_genre_analytics()
            print("Аналитика по жанрам:")
            for genre, count in analytics.items():
                print(f"{genre}: {count} книг")

        elif choice == "0":
            print("Выход из программы...")
            break

        else:
            print("Неверный выбор! Попробуйте снова.")

main()
