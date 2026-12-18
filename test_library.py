"""Unit tests for the Library Management System."""

import tempfile
import unittest
from datetime import date

from library.library import Library


class LibraryTest(unittest.TestCase):
    """Check the main library rules."""

    def setUp(self):
        """Build a small library in a temporary folder."""
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.library = Library(self.folder.name)
        self.library.add_book("B1", "Dune", "Frank Herbert", 1)
        self.library.add_member("M1", "Sara", "sara@example.com")
        self.library.add_member("M2", "Ali", "ali@example.com")

    def test_borrow_reduces_copies(self):
        """Borrowing takes one copy off the shelf."""
        self.library.borrow_book("B1", "M1")
        self.assertEqual(self.library.books["B1"].available, 0)

    def test_unavailable_book_is_refused(self):
        """Borrowing with no copies left is refused."""
        self.library.borrow_book("B1", "M1")
        with self.assertRaises(ValueError):
            self.library.borrow_book("B1", "M2")

    def test_late_return_is_fined(self):
        """Returning four days late costs 2.00."""
        self.library.borrow_book("B1", "M1", date(2026, 1, 1))
        fine = self.library.return_book("B1", "M1", date(2026, 1, 19))
        self.assertEqual(fine, 2.0)

    def test_duplicate_book_is_refused(self):
        """Adding an existing book ID is refused."""
        with self.assertRaises(ValueError):
            self.library.add_book("B1", "Emma", "Jane Austen", 1)

    def test_data_survives_save_and_load(self):
        """A saved loan is still there after reloading."""
        self.library.borrow_book("B1", "M1")
        self.library.save()
        copy = Library(self.folder.name)
        copy.load()
        self.assertEqual(copy.members["M1"].borrowed, ["B1"])


if __name__ == "__main__":
    unittest.main()
