from .library import Library
from .book import Book
from .member import Member

def menu():
    print("""
================================
    LIBRARY MANAGEMENT SYSTEM
================================
1. Add Book
2. Register Member
3. Borrow Book
4. Return Book
5. Search Books
6. View All Books
7. View Members
8. View Overdue Books
9. Save & Exit
0. Exit
""")

def main():
    lib = Library()

    while True:
        menu()
        choice = input("Enter choice: ")

        if choice == "1":
            title = input("Title: ")
            author = input("Author: ")
            isbn = input("ISBN: ")
            year = input("Year: ")
            lib.add_book(Book(title, author, isbn, year))

        elif choice == "2":
            name = input("Name: ")
            mid = input("Member ID: ")
            lib.register_member(Member(name, mid))

        elif choice == "3":
            mid = input("Member ID: ")
            isbn = input("ISBN: ")
            print(lib.borrow_book(mid, isbn))

        elif choice == "4":
            mid = input("Member ID: ")
            isbn = input("ISBN: ")
            print(lib.return_book(mid, isbn))

        elif choice == "5":
            key = input("Search keyword: ")
            for b in lib.search_books(key):
                print(b)

        elif choice == "6":
            for b in lib.books.values():
                print(b)

        elif choice == "7":
            for m in lib.members.values():
                print(m)

        elif choice == "8":
            for b in lib.overdue_books():
                print(b)

        elif choice == "9":
            lib.save_data()
            print("Saved successfully.")
            break

        elif choice == "0":
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()