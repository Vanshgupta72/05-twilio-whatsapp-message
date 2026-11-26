import json
from pathlib import Path
try:
    from .book import Book
except ImportError:  # Supports `python main.py` from this subfolder.
    from book import Book

class Library:
    def __init__(self, storage_path=None):
        project_dir = Path(__file__).resolve().parent
        self.storage_path = Path(storage_path) if storage_path else project_dir / "data" / "books.json"
        self.books = []
        self.load_books()

    def load_books(self):
        if not self.storage_path.exists():
            self.books = []
            return
        try:
            data = json.loads(self.storage_path.read_text(encoding="utf-8"))
            if not isinstance(data, list):
                raise ValueError("Books data must be a JSON list.")
            loaded = [Book.from_dict(item) for item in data]
            ids = [book.book_id for book in loaded]
            if len(ids) != len(set(ids)):
                raise ValueError("Book IDs must be unique.")
            self.books = loaded
        except (json.JSONDecodeError, OSError, KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"Could not load library data from {self.storage_path}: {exc}") from exc

    def save_books(self):
        self.storage_path.parent.mkdir(parents=True, exist_ok=True)
        payload = [book.to_dict() for book in self.books]
        temp_path = self.storage_path.with_suffix(self.storage_path.suffix + ".tmp")
        try:
            temp_path.write_text(json.dumps(payload, indent=4, ensure_ascii=False), encoding="utf-8")
            temp_path.replace(self.storage_path)
        finally:
            if temp_path.exists():
                temp_path.unlink()

    def add_book(self, book):
        if not isinstance(book, Book):
            raise TypeError("Expected a Book instance.")
        if any(existing.book_id == book.book_id for existing in self.books):
            return False
        self.books.append(book)
        try:
            self.save_books()
        except OSError:
            self.books.pop()
            raise
        return True

    def get_all_books(self):
        return list(self.books)

    def search_book(self, title):
        if not isinstance(title, str):
            raise ValueError("Book title must be text.")
        normalized = title.strip().casefold()
        if not normalized:
            return []
        return [book for book in self.books if book.title.casefold() == normalized]

    def issue_book(self, title):
        matches = self.search_book(title)
        if not matches:
            return "not_found"
        book = next((item for item in matches if item.available), None)
        if book is None:
            return "already_issued"
        book.available = False
        try:
            self.save_books()
        except OSError:
            book.available = True
            raise
        return "success"

    def return_book(self, title):
        matches = self.search_book(title)
        if not matches:
            return "not_found"
        book = next((item for item in matches if not item.available), None)
        if book is None:
            return "not_issued"
        book.available = True
        try:
            self.save_books()
        except OSError:
            book.available = False
            raise
        return "success"

    def remove_book(self, title):
        matches = self.search_book(title)
        if not matches:
            return False
        book = matches[0]
        index = self.books.index(book)
        self.books.pop(index)
        try:
            self.save_books()
        except OSError:
            self.books.insert(index, book)
            raise
        return True
