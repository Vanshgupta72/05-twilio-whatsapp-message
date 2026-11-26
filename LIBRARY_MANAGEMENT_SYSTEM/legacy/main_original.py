print("===== Library Management System =====")

from library import Library
from book import Book
            

book1 = Book(101, "Python", "Guido")
book2 = Book(102, "Java", "James")

library = Library()

library.add_book(book1)
library.add_book(book2)

while True:
    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Remove Book")
    print("7. Exit")

    try:
        choice = int(input("Enter your choice: "))

    except ValueError:
        print('You have given an invalid choice: ')
        continue

    

    if choice == 1:
        try:
            book_id = int(input('Enter the id of the book: '))

        except ValueError:
            print('You have given some invalid choice: ')
            continue


        title = input('Enter the title of the book: ').strip()
        author = input('Enter the author name: ').strip()

        if not title :
            print("Title can not be empty: ")
            continue

        if not author :
            print("Author can not be empty: ")
            continue

        if book_id <= 0:
            print("Book ID must be positive: ")
            continue
        
        book = Book(book_id,title,author)
        if library.add_book(book):
            print('Book added successfully: ')
        else: 
            print(f'Book id: {book_id} already exists: ')
        

    elif choice == 2:
        print('Here is the list of all the available books: ')
        library.display_books()

    elif choice == 3:
        title = input('Enter the title of the book: ').strip()
        library.search_book(title)

    elif choice == 4:
        title = input('Enter the title of the book: ').strip()
        library.issue_book(title)

    elif choice == 5:
        title = input('Enter the title of the book: ').strip()
        library.return_book(title)

    elif choice == 6:
        title = input('Enter the title of the book: ').strip()
        library.remove_book(title)

    elif choice == 7:
        print('Thank you for your visit: ')
        break

    else:
        print('You have given the invalid choice: ')


        

    

    



