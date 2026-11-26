from dataclasses import dataclass

@dataclass
class Book:
    book_id: int
    title: str
    author: str
    available: bool = True

    def __post_init__(self):
        if isinstance(self.book_id, bool) or not isinstance(self.book_id, int) or self.book_id <= 0:
            raise ValueError("Book ID must be a positive integer.")
        if not isinstance(self.title, str) or not isinstance(self.author, str):
            raise ValueError("Book title and author must be text.")
        self.title = self.title.strip()
        self.author = self.author.strip()
        if not self.title:
            raise ValueError("Book title cannot be empty.")
        if not self.author:
            raise ValueError("Book author cannot be empty.")
        if not isinstance(self.available, bool):
            raise ValueError("Book availability must be a boolean.")

    def __str__(self):
        status = "Available" if self.available else "Issued"
        return f"ID: {self.book_id} | {self.title} | {self.author} | {status}"

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "is_issued": not self.available,
        }

    @classmethod
    def from_dict(cls, data):
        if not isinstance(data, dict):
            raise ValueError("Each book record must be a JSON object.")
        issued = data.get("is_issued", False)
        if not isinstance(issued, bool):
            raise ValueError("'is_issued' must be a boolean.")
        try:
            raw_id = data["book_id"]
            if isinstance(raw_id, bool) or str(raw_id).strip() != str(int(raw_id)):
                raise ValueError
            book_id = int(raw_id)
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError("Book record must contain a valid integer book_id.") from exc
        return cls(
            book_id=book_id,
            title=data.get("title"),
            author=data.get("author"),
            available=not issued,
        )
