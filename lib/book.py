#!/usr/bin/env python3


class Book:
    """Represents a book carried by the bookstore."""

    def __init__(self, title, page_count):
        """Initialize a Book with a title and validated page count."""
        self.title = title
        # Assign through the property so initial values are validated
        self.page_count = page_count

    @property
    def page_count(self):
        """Return the book's page count."""
        return self._page_count

    @page_count.setter
    def page_count(self, value):
        """Set page_count if value is an integer (excluding booleans)."""
        # bool subclasses int in Python, so explicitly reject booleans
        if isinstance(value, int) and not isinstance(value, bool):
            self._page_count = value
        else:
            print("page_count must be an integer")

    def turn_page(self):
        """Simulate turning a page in the book."""
        print("Flipping the page...wow, you read fast!")