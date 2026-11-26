try:
    from .book import Book
    from .library import Library
except ImportError:
    from book import Book
    from library import Library


def display_books(library):
    books = library.get_all_books()
    if not books:
        print("No books found.")
        return
    for book in books:
        print(book)


def main():
    library = Library()
    print("===== Library Management System =====")

    while True:
        print("\n1. Add Book")
        print("2. Display Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Remove Book")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            try:
                book_id = int(input("Book ID: "))
                title = input("Title: ")
                author = input("Author: ")
                book = Book(book_id, title, author)
                if library.add_book(book):
                    print("Book added successfully.")
                else:
                    print(f"Book ID {book_id} already exists.")
            except ValueError as exc:
                print(f"Invalid book details: {exc}")

        elif choice == "2":
            display_books(library)

        elif choice == "3":
            title = input("Book title: ").strip()
            results = library.search_book(title)
            if results:
                for book in results:
                    print(book)
            else:
                print("Book not found.")

        elif choice == "4":
            result = library.issue_book(input("Book title: "))
            messages = {
                "success": "Book issued successfully.",
                "already_issued": "All matching copies are already issued.",
                "not_found": "Book not found.",
            }
            print(messages[result])

        elif choice == "5":
            result = library.return_book(input("Book title: "))
            messages = {
                "success": "Book returned successfully.",
                "not_issued": "This book is not currently issued.",
                "not_found": "Book not found.",
            }
            print(messages[result])

        elif choice == "6":
            if library.remove_book(input("Book title to remove: ")):
                print("Book removed successfully.")
            else:
                print("Book not found.")

        elif choice == "7":
            print("Thank you for using the Library Management System.")
            break

        else:
            print("Please enter a valid option (1-7).")


if __name__ == "__main__":
    main()
