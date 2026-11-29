"""Command handlers for contacts and birthdays."""

from colorama import Fore

from models import Record
from utils import input_error


def get_contact(book, name):
    """Find a contact or raise an error."""
    record = book.find(name)

    if record is None:
        raise ValueError(f"Contact '{name}' not found.")

    return record


# Contact management


@input_error
def add_contact(args, book):
    if len(args) < 2:
        raise ValueError("Usage: add [name] [phone]")

    *name_parts, phone = args
    name = " ".join(name_parts).strip()
    record = book.find(name)

    if record is None:
        record = Record(name, book=book)
        record.add_phone(phone)
        book.add_record(record)

        return Fore.GREEN + "Contact added."

    record.add_phone(phone)
    return Fore.GREEN + "Contact updated."


@input_error
def change_name(args, book):
    if len(args) != 2:
        raise ValueError("Usage: change-name [old name] [new name]")

    old_name, new_name = args
    get_contact(book, old_name)

    if old_name == new_name:
        return Fore.YELLOW + "Name is already the same."

    book.edit_name(old_name, new_name)
    return Fore.GREEN + "Contact name updated."


@input_error
def remove_contact(args, book):
    if not args:
        raise ValueError("Usage: remove [name]")

    name = " ".join(args)
    get_contact(book, name)
    book.delete(name)

    return Fore.GREEN + "Contact removed."


@input_error
def show_all(args, book):
    if args:
        raise ValueError("Usage: all")

    if not book:
        return Fore.YELLOW + "Address book is empty."

    return "\n".join(str(record) for record in book.values())


@input_error
def search_contacts(args, book):
    if not args:
        raise ValueError("Usage: search [name, phone or email]")

    results = book.search(" ".join(args))

    if not results:
        return Fore.YELLOW + "No contacts found."

    return "\n".join(str(record) for record in results)


# Phone management


@input_error
def change_contact(args, book):
    if len(args) < 3:
        raise ValueError("Usage: change [name] [old phone] [new phone]")

    *name_parts, old_phone, new_phone = args
    record = get_contact(book, " ".join(name_parts))
    record.edit_phone(old_phone, new_phone)

    return Fore.GREEN + "Contact updated."


@input_error
def show_phone(args, book):
    if not args:
        raise ValueError("Usage: phone [name]")

    record = get_contact(book, " ".join(args))

    if not record.phones:
        return Fore.YELLOW + "No phone numbers saved."

    return Fore.GREEN + "; ".join(str(phone) for phone in record.phones)


# Birthday management


@input_error
def add_birthday(args, book):
    if len(args) < 2:
        raise ValueError("Usage: add-birthday [name] [DD.MM.YYYY]")

    *name_parts, birthday = args
    record = get_contact(book, " ".join(name_parts))
    record.add_birthday(birthday)

    return Fore.GREEN + "Birthday added."


@input_error
def change_birthday(args, book):
    if len(args) < 2:
        raise ValueError("Usage: change-birthday [name] [DD.MM.YYYY]")

    *name_parts, birthday = args
    record = get_contact(book, " ".join(name_parts))
    record.edit_birthday(birthday)

    return Fore.GREEN + "Birthday updated."


@input_error
def remove_birthday(args, book):
    if not args:
        raise ValueError("Usage: remove-birthday [name]")

    record = get_contact(book, " ".join(args))
    record.remove_birthday()

    return Fore.GREEN + "Birthday removed."


@input_error
def show_birthday(args, book):
    if not args:
        raise ValueError("Usage: show-birthday [name]")

    record = get_contact(book, " ".join(args))

    if record.birthday is None:
        return Fore.YELLOW + "Birthday not set."

    return record.birthday.value.strftime("%d.%m.%Y")


@input_error
def birthdays(args, book):
    if len(args) > 1:
        raise ValueError("Usage: birthdays [number_of_days]")

    try:
        days = int(args[0]) if args else 7
    except ValueError:
        raise ValueError("The number of days must be an integer.")

    upcoming = book.get_upcoming_birthdays(days)

    if not upcoming:
        return Fore.GREEN + f"No birthdays in the next {days} days."

    return "\n".join(
        f"{person['name']}: {person['congratulation_date']}"
        for person in upcoming
    )


# Email management


@input_error
def add_email(args, book):
    if len(args) < 2:
        raise ValueError("Usage: add-email [name] [email]")

    *name_parts, email = args
    record = get_contact(book, " ".join(name_parts))
    record.add_email(email)

    return Fore.GREEN + "Email added."


@input_error
def change_email(args, book):
    if len(args) < 2:
        raise ValueError("Usage: change-email [name] [new email]")

    *name_parts, email = args
    record = get_contact(book, " ".join(name_parts))
    record.edit_email(email)

    return Fore.GREEN + "Email updated."


@input_error
def remove_email(args, book):
    if not args:
        raise ValueError("Usage: remove-email [name]")

    record = get_contact(book, " ".join(args))
    record.remove_email()

    return Fore.GREEN + "Email removed."


# Address management


@input_error
def add_address(args, book):
    if len(args) < 2:
        raise ValueError("Usage: add-address [name] [address]")

    # Multi-word contact names must be quoted.
    name = args[0]
    address = " ".join(args[1:])

    record = get_contact(book, name)
    record.add_address(address)

    return Fore.GREEN + "Address added."


@input_error
def change_address(args, book):
    if len(args) < 2:
        raise ValueError("Usage: change-address [name] [new address]")

    name = args[0]
    address = " ".join(args[1:])

    record = get_contact(book, name)
    record.edit_address(address)

    return Fore.GREEN + "Address updated."


@input_error
def remove_address(args, book):
    if not args:
        raise ValueError("Usage: remove-address [name]")

    record = get_contact(book, " ".join(args))
    record.remove_address()

    return Fore.GREEN + "Address removed."
