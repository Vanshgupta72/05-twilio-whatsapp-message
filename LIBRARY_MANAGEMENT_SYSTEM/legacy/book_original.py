class Book:

    def __init__(self,book_id,title,author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = True

    def __str__(self):  # For converting the object in human readable form  ( python ise khud call karta h  )
        return f"ID: {self.book_id}, Title: {self.title}, Author: {self.author}, Available: {self.available}"

    def to_dict(self):

        return{
            'book_id': self.book_id,
            'title': self.title,
            'author': self.author,
            'is_issued': not self.available
        }

    @classmethod

    def from_dict(cls,data):

        book = cls(
            data['book_id'],
            data['title'],
            data['author']
        )

        book.available = not data.get(
            "is_issued",
            False
        )

        return book