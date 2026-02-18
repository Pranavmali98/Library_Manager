import json
import os
from datetime import datetime
from .book import Book
from .member import Member

DATA_DIR = "data"
BOOK_FILE = os.path.join(DATA_DIR, "books.json")
MEMBER_FILE = os.path.join(DATA_DIR, "members.json")
BACKUP_DIR = os.path.join(DATA_DIR, "backup")

class Library:
    def __init__(self):
        self.books = {}
        self.members = {}
        self.load_data()

    def add_book(self, book):
        self.books[book.isbn] = book

    def register_member(self, member):
        self.members[member.member_id] = member

    def find_book(self, isbn):
        return self.books.get(isbn)

    def find_member(self, member_id):
        return self.members.get(member_id)

    def borrow_book(self, member_id, isbn):
        book = self.find_book(isbn)
        member = self.find_member(member_id)

        if not book or not member:
            return "Invalid book or member ID"

        if not member.can_borrow():
            return "Member reached borrow limit"

        success, msg = book.check_out(member_id)
        if success:
            member.borrow_book(isbn)
        return msg

    def return_book(self, member_id, isbn):
        book = self.find_book(isbn)
        member = self.find_member(member_id)

        if not book or not member:
            return "Invalid book or member ID"

        success, msg = book.return_book()
        if success:
            member.return_book(isbn)
            if book.is_overdue():
                return f"{msg}. Overdue by {book.days_overdue()} days"
        return msg

    def search_books(self, keyword):
        keyword = keyword.lower()
        return [
            book for book in self.books.values()
            if keyword in book.title.lower()
            or keyword in book.author.lower()
            or keyword in book.isbn
        ]

    def overdue_books(self):
        return [book for book in self.books.values() if book.is_overdue()]

    def save_data(self):
        os.makedirs(BACKUP_DIR, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        with open(BOOK_FILE, "w") as f:
            json.dump({k: v.to_dict() for k, v in self.books.items()}, f, indent=4)

        with open(MEMBER_FILE, "w") as f:
            json.dump({k: v.to_dict() for k, v in self.members.items()}, f, indent=4)

        # backup
        os.rename(BOOK_FILE, f"{BACKUP_DIR}/books_{timestamp}.json")
        os.rename(MEMBER_FILE, f"{BACKUP_DIR}/members_{timestamp}.json")

        with open(BOOK_FILE, "w") as f:
            json.dump({k: v.to_dict() for k, v in self.books.items()}, f, indent=4)

        with open(MEMBER_FILE, "w") as f:
            json.dump({k: v.to_dict() for k, v in self.members.items()}, f, indent=4)

    def load_data(self):
        os.makedirs(DATA_DIR, exist_ok=True)

        if os.path.exists(BOOK_FILE):
            with open(BOOK_FILE) as f:
                for k, v in json.load(f).items():
                    self.books[k] = Book.from_dict(v)

        if os.path.exists(MEMBER_FILE):
            with open(MEMBER_FILE) as f:
                for k, v in json.load(f).items():
                    self.members[k] = Member.from_dict(v)