
from datetime import date, timedelta


class BookNotAvailableError(Exception):
    pass


class Book:
    def __init__(self, book_id, title, author, genre):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.genre = genre
        self.available = True


class Library:
    def __init__(self):
        self.books = {}
        self.members = {}
        self.transactions = []

    def add_book(self, book):
        self.books[book.book_id] = book

    def add_member(self, member):
        self.members[member.member_id] = member

    def search_title(self, keyword):
        return [
            book for book in self.books.values()
            if keyword.lower() in book.title.lower()
        ]

    def borrow_book(self, member_id, book_id):
        member = self.members[member_id]
        book = self.books[book_id]

        if not book.available:
            raise BookNotAvailableError(
                f"{book.title} is not available."
            )

        if len(member.borrowed_books) >= member.borrow_limit():
            raise ValueError("Borrowing limit reached.")

        book.available = False
        member.borrowed_books.append(book_id)

        self.transactions.append({
            "member_id": member_id,
            "book_id": book_id,
            "genre": book.genre,
            "borrow_date": date.today(),
            "due_date": date.today() + timedelta(days=14),
            "return_date": None,
            "fine": 0
        })

    def return_book(self, member_id, book_id, overdue_days=0):
        member = self.members[member_id]

        if book_id not in member.borrowed_books:
            raise ValueError("Book not borrowed by this member.")

        book = self.books[book_id]
        fine = member.calculate_fine(overdue_days)

        member.borrowed_books.remove(book_id)
        book.available = True

        for transaction in reversed(self.transactions):
            if (
                transaction["member_id"] == member_id
                and transaction["book_id"] == book_id
                and transaction["return_date"] is None
            ):
                transaction["return_date"] = date.today()
                transaction["fine"] = fine
                break

        return fine
