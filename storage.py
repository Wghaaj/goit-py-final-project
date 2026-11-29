"""Save and load contacts and notes using pickle."""

import pickle
from pathlib import Path

from models import AddressBook
from notes import Notebook


# Store application data in the user's home directory.
DATA_DIR = Path.home() / ".personal_assistant"
DATA_FILE = DATA_DIR / "addressbook.pkl"


def save_data(book, notebook, filename=DATA_FILE):
    path = Path(filename)
    path.parent.mkdir(parents=True, exist_ok=True)

    payload = {
        "book": book,
        "notebook": notebook,
    }

    with path.open("wb") as file:
        pickle.dump(payload, file)


def restore_book(book):
    """Restore address book references for saved contacts."""
    for record in book.values():
        record.book = book

    return book


def load_data(filename=DATA_FILE):
    try:
        with Path(filename).open("rb") as file:
            data = pickle.load(file)

    except (
        FileNotFoundError,
        EOFError,
        pickle.UnpicklingError,
        AttributeError,
        ModuleNotFoundError,
    ):
        return AddressBook(), Notebook()

    # Support older files containing only contacts.
    if isinstance(data, AddressBook):
        return restore_book(data), Notebook()

    # Restore contacts and notes from the current save format.
    if isinstance(data, dict):
        book = data.get("book")
        notebook = data.get("notebook")

        if not isinstance(book, AddressBook):
            book = AddressBook()

        if not isinstance(notebook, Notebook):
            notebook = Notebook()

        return restore_book(book), notebook

    return AddressBook(), Notebook()
