import json
from copy import deepcopy

from inventory.data import BOOKS
from inventory.errors import InventoryError


def save_books(books: list[dict], path: str = "books.json") -> None:
    """Save books to a JSON file."""

    try:
        with open(path, "w", encoding="utf-8") as file:
            json.dump(books, file, indent=4)
    except OSError as e:
        raise InventoryError("Unable to save books.") from e
    else:
        print("Books saved successfully.")
    finally:
        print("Storage operation finished")


def load_books(path: str = "books.json") -> list[dict]:
    """Load books from a JSON file."""

    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return BOOKS.copy()
    except json.JSONDecodeError as e:
        raise InventoryError("books.json is corrupted") from e
    except OSError as e:
        raise InventoryError("Unable to load books.") from e
    finally:
        print("Storage operation finished")