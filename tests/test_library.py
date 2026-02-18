from library_system.library import Library
from library_system.book import Book
from library_system.member import Member

def test_library_flow():
    lib = Library()
    lib.add_book(Book("Test", "A", "111"))
    lib.register_member(Member("User", "U1"))
    assert "successfully" in lib.borrow_book("U1", "111").lower()