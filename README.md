# Library Management System

A menu-driven Python program that helps a small community library manage
its books, members and loans. It was written for the B100B Python
Programming module by Mandar Sachin Dhake.

**Purpose:** let a volunteer at a library counter see which books are in,
lend and return books, and spot overdue loans and fines, without paper
records or spreadsheets. Data is saved in CSV files, so nothing is lost
when the program is closed.

## Installation and execution

Requires Python 3.8 or newer. No extra packages are needed.

1. Download or clone this repository and open the folder in a terminal
   (or in VS Code, with File > Open Folder).
2. Run the program:

       python main.py

3. Run the automated tests:

       python -m unittest discover -s tests -t .

On macOS or Linux, use `python3` if `python` is not found.

## Example usage

    ===== Library Management System =====
    1. List books
    2. Search books
    3. Add book
    4. List members
    5. Register member
    6. Borrow book
    7. Return book
    8. Overdue report
    0. Exit

    Choose an option: 6
    Book ID: B002
    Member ID: M002
    Borrowed. Due back on 2026-12-30

    Choose an option: 6
    Book ID: B999
    Member ID: M002
    Error: Unknown book ID: B999

The sample loan in `data/loans.csv` is due back on 4 December 2026, so
the overdue report (option 8) shows a late book and a fine of 0.50 for
every day since then.

## Key features

- Add, list and search books (search ignores capital letters)
- Register and list members
- Borrow and return books (limit of 3 per member, 14-day loans)
- Late fines of 0.50 per day and an overdue report
- Data saved to CSV files, with clear error messages instead of crashes
- Automated unit tests

## Files

- `main.py`: the menu and user input
- `library/book.py`, `library/member.py`, `library/loan.py`: the Book,
  Member and Loan classes
- `library/library.py`: the Library class, which holds the library rules
- `library/storage.py`: reading and writing the CSV files
- `data/`: sample data (books, members and loans)
- `tests/test_library.py`: unit tests
