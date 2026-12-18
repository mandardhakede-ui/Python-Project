"""Loan class: one borrowing record."""

from datetime import date, timedelta

LOAN_DAYS = 14
FINE_PER_DAY = 0.50


class Loan:
    """Links a member to a borrowed book and its dates."""

    def __init__(self, book_id, member_id, loan_date=None,
                 return_date=None):
        """Create a loan; dates may be date objects or ISO text."""
        self.book_id = book_id
        self.member_id = member_id
        self.loan_date = self._parse(loan_date) or date.today()
        self.return_date = self._parse(return_date)

    @staticmethod
    def _parse(value):
        """Turn ISO text into a date; empty text becomes None."""
        if isinstance(value, str):
            return date.fromisoformat(value) if value else None
        return value

    def due_date(self):
        """Return the date the book should come back."""
        return self.loan_date + timedelta(days=LOAN_DAYS)

    def is_active(self):
        """Return True if the book has not been returned."""
        return self.return_date is None

    def days_overdue(self, today=None):
        """Return how many days late the loan is (never negative)."""
        end = self.return_date or today or date.today()
        return max((end - self.due_date()).days, 0)

    def fine(self, today=None):
        """Return the late fee for this loan."""
        return self.days_overdue(today) * FINE_PER_DAY

    def close(self, today=None):
        """Mark the loan as returned."""
        self.return_date = today or date.today()

    def to_dict(self):
        """Return the loan as a dictionary for saving."""
        return {"book_id": self.book_id, "member_id": self.member_id,
                "loan_date": self.loan_date.isoformat(),
                "return_date": (self.return_date.isoformat()
                                if self.return_date else "")}

    @classmethod
    def from_dict(cls, row):
        """Build a loan from a CSV row."""
        return cls(**row)
