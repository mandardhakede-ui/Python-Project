"""Menu-driven interface for the Library Management System."""

import csv
import os
import sys

from library.library import Library

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")

MENU = """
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
"""


def ask(prompt):
    """Ask the user for input and trim spaces."""
    return input(f"{prompt}: ").strip()


def show(items, empty_message="Nothing to show"):
    """Print each item, or a message if there are none."""
    for item in items:
        print(item)
    if not items:
        print(empty_message)


def show_overdue(library):
    """Print every overdue loan with its fine."""
    lines = [
        f"{library.books[loan.book_id].title}, "
        f"{library.members[loan.member_id].name}: "
        f"{loan.days_overdue()} days late, fine {loan.fine():.2f}"
        for loan in library.overdue_loans()
    ]
    show(lines, "No overdue books")


def handle(choice, library):
    """Carry out one menu choice. Return True if data changed."""
    if choice == "1":
        show(list(library.books.values()))
    elif choice == "2":
        show(library.search_books(ask("Keyword")), "No matching books")
    elif choice == "3":
        library.add_book(ask("Book ID").upper(), ask("Title"),
                         ask("Author"), ask("Copies"))
        print("Book added")
        return True
    elif choice == "4":
        show(list(library.members.values()))
    elif choice == "5":
        library.add_member(ask("Member ID").upper(), ask("Name"),
                           ask("Email"))
        print("Member registered")
        return True
    elif choice == "6":
        loan = library.borrow_book(ask("Book ID").upper(),
                                   ask("Member ID").upper())
        print(f"Borrowed. Due back on {loan.due_date()}")
        return True
    elif choice == "7":
        fine = library.return_book(ask("Book ID").upper(),
                                   ask("Member ID").upper())
        print(f"Returned. Fine to pay: {fine:.2f}")
        return True
    elif choice == "8":
        show_overdue(library)
    else:
        print("Invalid choice. Please enter a number from the menu")
    return False


def main():
    """Load the data and run the menu until the user exits."""
    library = Library(DATA_DIR)
    try:
        library.load()
    except (OSError, ValueError, TypeError, KeyError, csv.Error) as error:
        sys.exit(f"Could not load data: {error}")

    while True:
        print(MENU)
        try:
            choice = ask("Choose an option")
            if choice == "0":
                break
            if handle(choice, library):
                library.save()
        except ValueError as error:
            print(f"Error: {error}")
        except OSError as error:
            print(f"File error, changes not saved: {error}")
        except (EOFError, KeyboardInterrupt):
            print()
            break
    print("Goodbye!")


if __name__ == "__main__":
    main()

