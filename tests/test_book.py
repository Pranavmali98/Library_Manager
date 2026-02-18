from library_system.book import Book

def test_book_creation():
    book = Book("Python", "Author", "123")
    assert book.available