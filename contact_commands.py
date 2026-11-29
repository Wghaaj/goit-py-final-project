"""Command handlers for contacts and birthdays."""

from colorama import Fore
from models import Record
from utils import input_error


@input_error
def change_name(args, book):
    raw = " ".join(args).strip()
    if "|" not in raw:
        raise ValueError(Fore.RED + "Usage: change-name [old_name] | [new_name]")
    old_name, new_name = [part.strip() for part in raw.split("|", 1)]
    if old_name == new_name:
        return Fore.YELLOW + "Name is already the same."
    if not old_name or not new_name:
        raise ValueError(Fore.RED + "Usage: change-name [old_name] | [new_name]")

    record = book.find(old_name)
    if record is None:
        raise ValueError(Fore.MAGENTA + f"Contact '{old_name}' not found.")
    book.edit_name(old_name, new_name)
    return Fore.GREEN + "Contact name updated."


# Contact management


@input_error
def add_contact(args, book):
    if len(args) < 2:
        raise ValueError(Fore.RED + "Usage: add [name] [phone]")

    *name_parts, phone = args
    name = " ".join(name_parts).strip()
    record = book.find(name)

    # Create a new contact or add a phone to an existing one.
    if record is None:
        record = Record(name, book=book)
        book.add_record(record)
        try:
            record.add_phone(phone)
        except ValueError:
            book.data.pop(record.name.value, None)
            raise
        return Fore.GREEN + "Contact added."

    record.add_phone(phone)
    return Fore.GREEN + "Contact updated."


@input_error
def remove_contact(args, book):
    if len(args) < 1:
        raise ValueError(Fore.RED + "Usage: remove [name]")

    name = " ".join(args)
    record = book.find(name)
    if record is None:
        raise ValueError(Fore.MAGENTA + f"Contact '{name}' not found.")

    book.delete(name)

    return Fore.GREEN + "Contact removed."


@input_error
def change_contact(args, book):
    if len(args) < 3:
        raise ValueError(Fore.RED + "Usage: change [name] [old phone] [new phone]")

    *name_parts, old_phone, new_phone = args
    name = " ".join(name_parts)
    record = book.find(name)
    if record is None:
        raise ValueError(Fore.MAGENTA + f"Contact '{name}' not found.")

    record.edit_phone(old_phone, new_phone)
    return Fore.GREEN + "Contact updated."


@input_error
def show_phone(args, book):
    if len(args) < 1:
        raise ValueError(Fore.RED + "Usage: phone [name]")

    name = " ".join(args)
    record = book.find(name)
    if record is None:
        raise ValueError(Fore.MAGENTA + f"Contact '{name}' not found.")

    return (
        Fore.GREEN + "; ".join(str(phone) for phone in record.phones)
        or Fore.YELLOW + "No phone numbers saved."
    )


@input_error
def show_all(args, book):
    if args:
        raise ValueError(Fore.RED + "Usage: all")

    if not book:
        return Fore.YELLOW + "Address book is empty."

    return "\n".join(str(record) for record in book.values())


@input_error
def search_contacts(args, book):
    if not args:
        raise ValueError(Fore.RED + "Usage: search [name, phone or email]")

    query = " ".join(args)
    results = book.search(query)

    if not results:
        return Fore.YELLOW + "No contacts found."

    return "\n".join(str(record) for record in results)


# Phone management


# Birthday management


@input_error
def add_birthday(args, book):
    if len(args) < 2:
        raise ValueError(Fore.RED + "Usage: add-birthday [name] [DD.MM.YYYY]")

    *name_parts, birthday = args
    name = " ".join(name_parts)
    record = book.find(name)
    if record is None:
        raise ValueError(Fore.MAGENTA + f"Contact '{name}' not found.")

    record.add_birthday(birthday)

    return Fore.GREEN + "Birthday added."


@input_error
def remove_birthday(args, book):
    if len(args) < 1:
        raise ValueError(Fore.RED + "Usage: remove-birthday [name]")

    name = " ".join(args)
    record = book.find(name)
    if record is None:
        raise ValueError(Fore.MAGENTA + f"Contact '{name}' not found.")

    record.remove_birthday()
    return Fore.GREEN + "Birthday removed."


@input_error
def change_birthday(args, book):
    if len(args) < 2:
        raise ValueError(Fore.RED + "Usage: change-birthday [name] [DD.MM.YYYY]")

    *name_parts, new_birthday = args
    name = " ".join(name_parts)
    record = book.find(name)
    if record is None:
        raise ValueError(Fore.MAGENTA + f"Contact '{name}' not found.")

    record.edit_birthday(new_birthday)

    return Fore.GREEN + "Birthday updated."


@input_error
def show_birthday(args, book):
    if len(args) < 1:
        raise ValueError(Fore.RED + "Usage: show-birthday [name]")

    name = " ".join(args)
    record = book.find(name)
    if record is None:
        raise ValueError(Fore.MAGENTA + f"Contact '{name}' not found.")
    if record.birthday is None:
        return Fore.YELLOW + "Birthday not set."

    return record.birthday.value.strftime("%d.%m.%Y")


@input_error
def birthdays(args, book):
    if len(args) > 1:
        raise ValueError("Usage: birthdays [number_of_days]")

    # Use a seven-day period unless the user specifies another one.
    try:
        days = int(args[0]) if args else 7
    except ValueError:
        raise ValueError("The number of days must be an integer.")

    upcoming = book.get_upcoming_birthdays(days)

    if not upcoming:
        return Fore.GREEN + f"No birthdays in the next {days} days."

    return "\n".join(
        f"{person['name']}: {person['congratulation_date']}" for person in upcoming
    )


# Email management


@input_error
def add_email(args, book):
    if len(args) < 2:
        raise ValueError(Fore.RED + "Usage: add-email [name] [email@gmail.com]")

    *name_parts, email = args
    name = " ".join(name_parts)
    record = book.find(name)
    if record is None:
        raise ValueError(Fore.MAGENTA + f"Contact '{name}' not found.")
    record.add_email(email)
    return Fore.GREEN + "Email added."


@input_error
def change_email(args, book):
    if len(args) < 2:
        raise ValueError(Fore.RED + "Usage: [name] [new_email('email@gmail.com')]")

    *name_parts, new_email = args
    name = " ".join(name_parts)
    record = book.find(name)
    if record is None:
        raise ValueError(Fore.MAGENTA + f"Contact '{name}' not found.")
    record.edit_email(new_email)
    return Fore.GREEN + "Email changed."


@input_error
def remove_email(args, book):
    if len(args) < 1:
        raise ValueError(Fore.RED + "Usage: remove-email [name]")

    name = " ".join(args)
    record = book.find(name)
    if record is None:
        raise ValueError(Fore.MAGENTA + f"Contact '{name}' not found.")
    record.remove_email()
    return Fore.GREEN + "Email removed."


# Address management


@input_error
def add_address(args, book):
    raw = " ".join(args).strip()
    if raw.count("|") != 1:
        raise ValueError(Fore.RED + "Usage: add-address [name] | [address]")
    name, address = [part.strip() for part in raw.split("|", 1)]
    if not name or not address:
        raise ValueError(Fore.RED + "Usage: add-address [name] | [address]")
    record = book.find(name)
    if record is None:
        raise ValueError(Fore.MAGENTA + f"Contact '{name}' not found.")

    record.add_address(address)

    return Fore.GREEN + "Address added."


@input_error
def remove_address(args, book):
    if len(args) < 1:
        raise ValueError(Fore.RED + "Usage: remove-address [name]")
    name = " ".join(args)
    record = book.find(name)
    if record is None:
        raise ValueError(Fore.MAGENTA + f"Contact '{name}' not found.")
    record.remove_address()
    return Fore.GREEN + "Address removed."


@input_error
def change_address(args, book):
    raw = " ".join(args).strip()
    if raw.count("|") != 1:
        raise ValueError(Fore.RED + "Usage: change-address [name] | [address]")
    name, new_address = [part.strip() for part in raw.split("|", 1)]
    if not name or not new_address:
        raise ValueError(Fore.RED + "Usage: change-address [name] | [address]")
    record = book.find(name)
    if record is None:
        raise ValueError(Fore.MAGENTA + f"Contact '{name}' not found.")
    record.edit_address(new_address)
    return Fore.GREEN + "Address updated."
