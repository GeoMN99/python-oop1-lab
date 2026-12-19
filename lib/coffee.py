#!/usr/bin/env python3


class Coffee:
    """Represents a coffee beverage carried by the bookstore."""

    VALID_SIZES = ("Small", "Medium", "Large")

    def __init__(self, size, price):
        """Initialize a Coffee with a validated size and price."""
        # Assign through the property so initial values are validated
        self.size = size
        self.price = price

    @property
    def size(self):
        """Return the coffee size."""
        return self._size

    @size.setter
    def size(self, value):
        """Set size if value is Small, Medium, or Large."""
        if value in self.VALID_SIZES:
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    def tip(self):
        """Add 1 to the price and print a thank-you message."""
        # Increase price by 1 for the tip
        self.price += 1
        # \u2019 matches the curly apostrophe (’) asserted in coffee_test.py
        print("This coffee is great, here\u2019s a tip!")