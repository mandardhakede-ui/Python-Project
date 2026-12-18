"""Member class: a person who can borrow books."""

MAX_LOANS = 3


class Member:
    """A registered library member."""

    def __init__(self, member_id, name, email):
        """Create a member with no books on loan."""
        self.member_id = member_id
        self.name = name
        self.email = email
        self.borrowed = []

    def can_borrow(self):
        """Return True if the member is under the loan limit."""
        return len(self.borrowed) < MAX_LOANS

    def add_book(self, book_id):
        """Record that the member now holds a book."""
        if not self.can_borrow():
            raise ValueError(f"{self.name} already has {MAX_LOANS} books")
        if self.has_book(book_id):
            raise ValueError(f"{self.name} already has this book")
        self.borrowed.append(book_id)

    def remove_book(self, book_id):
        """Record that the member has returned a book."""
        if not self.has_book(book_id):
            raise ValueError(f"{self.name} has not borrowed {book_id}")
        self.borrowed.remove(book_id)

    def has_book(self, book_id):
        """Return True if the member currently holds the book."""
        return book_id in self.borrowed

    def to_dict(self):
        """Return the saved fields (loans are stored separately)."""
        return {"member_id": self.member_id, "name": self.name,
                "email": self.email}

    @classmethod
    def from_dict(cls, row):
        """Build a member from a CSV row."""
        return cls(**row)

    def __str__(self):
        """Return a one-line description for display."""
        return (f"{self.member_id}: {self.name} <{self.email}> "
                f"({len(self.borrowed)} on loan)")
