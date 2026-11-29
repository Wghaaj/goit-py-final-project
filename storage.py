"""Save and load the address book using pickle."""

import pickle
from models import AddressBook


def save_data(book, filename="addressbook.pkl"):
    with open(filename, "wb") as file:
        pickle.dump(book, file)


def load_data(filename="addressbook.pkl"):
    try:
        with open(filename, "rb") as file:
            book = pickle.load(file)
    except FileNotFoundError:
        return AddressBook()

    for record in book.data.values():
        record.book = book
    return book
