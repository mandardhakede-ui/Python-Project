"""Book class: one title held by the library."""


class Book:
    """A title in the catalogue, with one or more copies."""

    def __init__(self, book_id, title, author, total, available=None):
        """Create a book; all copies are available by default."""
        self.book_id = book_id
        self.title = title
        self.author = author
        self.total = int(total)
        self.available = self.total if available is None else int(available)
        if not 0 <= self.available <= self.total:
            raise ValueError(f"Invalid copy count for book {book_id}")

    def is_available(self):
        """Return True if at least one copy is on the shelf."""
        return self.available > 0

    def lend(self):
        """Take one copy off the shelf."""
        if not self.is_available():
            raise ValueError(f"No copies of '{self.title}' are available")
        self.available -= 1

    def take_back(self):
        """Put one returned copy back on the shelf."""
        if self.available >= self.total:
            raise ValueError(f"All copies of '{self.title}' are already in")
        self.available += 1

    def matches(self, keyword):
        """Return True if the keyword is in the title or author."""
        keyword = keyword.lower()
        return (keyword in self.title.lower()
                or keyword in self.author.lower())

    def to_dict(self):
        """Return the book as a dictionary for saving."""
        return dict(vars(self))

    @classmethod
    def from_dict(cls, row):
        """Build a book from a CSV row."""
        return cls(**row)

    def __str__(self):
        """Return a one-line description for display."""
        return (f"{self.book_id}: {self.title} by {self.author} "
                f"({self.available}/{self.total} available)")
