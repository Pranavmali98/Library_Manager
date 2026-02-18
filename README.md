#  Library Management System (OOP – Python)

A **menu-driven Library Management System** built using **Object-Oriented Programming (OOP)** principles in Python.  
This project demonstrates real-world usage of **classes, objects, inheritance, file handling, and modular design**.

---

##  Project Objective

To design and implement a library system that allows:
- Managing books and members
- Borrowing and returning books
- Tracking due dates and overdue books
- Persisting data using JSON files
- Applying OOP concepts in a real-world scenario

---

##  OOP Concepts Used

- **Classes & Objects** – Book, Member, Library
- **Encapsulation** – Data and behavior bundled in classes
- **Abstraction** – Library class manages all operations
- **Composition** – Library contains Book and Member objects
- **Class & Instance Variables**
- **Special Methods** – `__init__`, `__str__`
- **Modular Design** – Separate files for each class

---

##  Project Structure
week5-Library-Management/
│
│── library_system/
│ ├── init.py
│ ├── book.py # Book class
│ ├── member.py # Member class
│ ├── library.py # Library controller class
│ └── main.py # Menu-driven application
│
│── data/
│ ├── books.json # Book data storage
│ ├── members.json # Member data storage
│ └── backup/ # Automatic backups
│
│── tests/
│ ├── test_book.py
│ ├── test_member.py
│ └── test_library.py
│
│── requirements.txt
│── README.md

---

##  Features

-  Add, search, and view books
-  Register and manage members
-  Borrow and return books
-  Due date & overdue calculation
-  JSON-based data persistence
-  Automatic backup creation
-  Basic unit tests
-  User-friendly console menu

---

##  How to Run the Project

### 🔹 Step 1: Navigate to project root
```bash
cd week5-Library-Management
```

```bash
python -m library_system.main
```

 Note:
The project uses relative imports, so it must be run as a package using -m.

## Sample Menu Output:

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

## Data Persistence

- Book and member data are stored in JSON files
- Automatic backups are created before saving
- Data reloads automatically on program restart

## Learning Outcomes

- Strong understanding of Python OOP fundamentals
- Experience with real-world class design
- Hands-on practice with file handling
- Understanding of Python package structure
- Improved problem-solving and debugging skills

**Author**
Pranav Mali
The Developers Arena Intern