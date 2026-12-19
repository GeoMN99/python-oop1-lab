# Bookstore OOP Lab

A Python object-oriented programming project modeling two items sold in a bookstore: `Book` and `Coffee`. Both classes use `@property` getters and setters to validate attribute updates and include methods for reading a book and tipping for coffee.

## Features

* **`Book` (`lib/book.py`)**
  * **Attributes:** `title`, `page_count`
  * **Validation:** Ensures `page_count` is an integer (excluding booleans); prints `page_count must be an integer` otherwise without overwriting the existing value.
  * **Method:** `turn_page()` prints `Flipping the page...wow, you read fast!`
* **`Coffee` (`lib/coffee.py`)**
  * **Attributes:** `size`, `price`
  * **Validation:** Ensures `size` is `Small`, `Medium`, or `Large`; prints `size must be Small, Medium, or Large` otherwise without overwriting the existing value.
  * **Method:** `tip()` increases `price` by `1` and prints `This coffee is great, here’s a tip!`

## Test Results

![Passing pytest output](assets/pytest-passing.png)

## Installation

1. Clone this repository and move into the project folder:
   ```bash
   git clone git@github.com:GeoMN99/python-oop1-lab.git
   cd python-oop1-lab
   ```
2. Install dependencies and enter the virtual environment:
   ```bash
   pipenv install
   pipenv shell
   ```
   *(If Python 3.8.13 is not installed on your system, pass your local Python 3 interpreter instead: `pipenv install --python $(which python3)`.)*

## Usage

```python
from lib.book import Book
from lib.coffee import Coffee

book = Book("And Then There Were None", 272)
book.turn_page()  # Flipping the page...wow, you read fast!
book.page_count = "not an integer"  # page_count must be an integer

coffee = Coffee(size="Large", price=3.50)
coffee.tip()  # This coffee is great, here’s a tip! (updates price to 4.5)
coffee.size = "Venti"  # size must be Small, Medium, or Large
```

## Running Tests

Run all 7 tests across both classes:

```bash
pytest
```

Or run each suite individually with fail-fast mode:

```bash
pytest -x lib/testing/book_test.py
pytest -x lib/testing/coffee_test.py
```

*(On Python 3.12+, add `-W ignore::DeprecationWarning` to silence deprecation warnings from `pytest 7.2.1`.)*

## Project Structure

* `lib/book.py` — `Book` class implementation
* `lib/coffee.py` — `Coffee` class implementation
* `lib/testing/book_test.py` — Unit tests for `Book`
* `lib/testing/coffee_test.py` — Unit tests for `Coffee`
* `debug.py` — Interactive debugging entry point

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.

## License

See [LICENSE.md](LICENSE.md) for license details.

## Resources & Acknowledgments

* [Python Documentation: Classes](https://docs.python.org/3/tutorial/classes.html)
* Base curriculum lab from [learn-co-curriculum/python-oop1-lab](https://github.com/learn-co-curriculum/python-oop1-lab)