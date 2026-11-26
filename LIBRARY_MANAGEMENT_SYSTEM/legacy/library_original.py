import json

class Library:

    def __init__(self):
        self.books = []

    def add_book(self,book):
        for existing_book in self.books:
            if existing_book.book_id == book.book_id:
                return False
        self.books.append(book)
        self.save_books()
        return True

    def display_books(self):
        if not self.books:
            print('No books available: ')
            return
        
        for book in self.books:
            print(book)
        

    def search_book(self,title):
        for book in self.books:
            if book.title.lower() == title.lower():
                print(book)
                return
        print(f"Book with the given title : {title} not found")

    def issue_book(self,title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if book.available:
                    print('Book issued successfully: ')
                    self.save_books()
                    book.available = False
                    return 
                
                else:
                    print('Book is alraedy issued: ')
                    return 
        print('Book not found in the library')

    def return_book(self,title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if not book.available:
                    book.available = True
                    print('Book returned successfully: ')
                    return 

                else:
                    print("Book is not issued yet: ")
                    return 

        print('No such book found in library: ')

    def remove_book(self,title):
        for book in self.books:
            if book.title.lower() == title.lower():
                self.books.remove(book)
                print('Book removed successfully: ')
                return
        print('No such book found in libraray:  ')

    def save_books(self):

     data = []

     for book in self.books:

        data.append(book.to_dict())

     with open("books.json", "w") as file:

        json.dump(
            data,
            file,
            indent=4
        )