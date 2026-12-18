"""Library class: the rules that connect books, members and loans."""

import os

from library.book import Book
from library.loan import Loan
from library.member import Member
from library.storage import read_rows, write_rows


class Library:
    """Manage the catalogue, the members and the loan records."""

    def __init__(self, data_dir="data"):
        """Create an empty library that saves to data_dir."""
        self.data_dir = data_dir
        self.books = {}
        self.members = {}
        self.loans = []

    def add_book(self, book_id, title, author, copies):
        """Add a new book after checking the details."""
        if not all((book_id, title, author)):
            raise ValueError("ID, title and author cannot be empty")
        if book_id in self.books:
            raise ValueError(f"Book ID {book_id} already exists")
        if not str(copies).isdecimal() or int(copies) < 1:
            raise ValueError("Copies must be a whole number, 1 or more")
        self.books[book_id] = Book(book_id, title, author, copies)

    def add_member(self, member_id, name, email):
        """Register a new member after checking the details."""
        if not member_id or not name or "@" not in email:
            raise ValueError("Need an ID, a name and a valid email")
        if member_id in self.members:
            raise ValueError(f"Member ID {member_id} already exists")
        self.members[member_id] = Member(member_id, name, email)

    def _find(self, book_id, member_id):
        """Return the matching book and member, or raise an error."""
        if book_id not in self.books:
            raise ValueError(f"Unknown book ID: {book_id}")
        if member_id not in self.members:
            raise ValueError(f"Unknown member ID: {member_id}")
        return self.books[book_id], self.members[member_id]

    def borrow_book(self, book_id, member_id, today=None):
        """Lend a book and return the new loan."""
        book, member = self._find(book_id, member_id)
        if not book.is_available():
            raise ValueError(f"No copies of '{book.title}' are available")
        member.add_book(book_id)
        book.lend()
        loan = Loan(book_id, member_id, today)
        self.loans.append(loan)
        return loan

    def return_book(self, book_id, member_id, today=None):
        """Return a book and give back the fine owed."""
        book, member = self._find(book_id, member_id)
        for loan in self.loans:
            if (loan.is_active() and loan.book_id == book_id
                    and loan.member_id == member_id):
                member.remove_book(book_id)
                book.take_back()
                loan.close(today)
                return loan.fine()
        raise ValueError("No active loan found for that book and member")

    def search_books(self, keyword):
        """Return books whose title or author matches."""
        return [b for b in self.books.values() if b.matches(keyword)]

    def overdue_loans(self, today=None):
        """Return active loans that are past their due date."""
        return [loan for loan in self.loans
                if loan.is_active() and loan.days_overdue(today) > 0]

    def load(self):
        """Load all records from the CSV files."""
        for row in read_rows(self._path("books")):
            book = Book.from_dict(row)
            self.books[book.book_id] = book
        for row in read_rows(self._path("members")):
            member = Member.from_dict(row)
            self.members[member.member_id] = member
        for row in read_rows(self._path("loans")):
            loan = Loan.from_dict(row)
            if loan.is_active():
                self._find(loan.book_id, loan.member_id)
                self.members[loan.member_id].add_book(loan.book_id)
            self.loans.append(loan)

    def save(self):
        """Save all records to the CSV files."""
        tables = {
            "books": (["book_id", "title", "author", "total", "available"],
                      self.books.values()),
            "members": (["member_id", "name", "email"],
                        self.members.values()),
            "loans": (["book_id", "member_id", "loan_date", "return_date"],
                      self.loans),
        }
        for name, (fields, items) in tables.items():
            write_rows(self._path(name), fields,
                       [item.to_dict() for item in items])

    def _path(self, name):
        """Return the file path for a table name."""
        return os.path.join(self.data_dir, f"{name}.csv")
