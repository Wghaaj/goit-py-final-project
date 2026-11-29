"""Command syntax, aliases and intelligent suggestions."""

from difflib import get_close_matches


COMMANDS = {
    # Contacts
    "hello": "hello",
    "add": "add [name] [phone]",
    "remove": "remove [name]",
    "change-name": 'change-name "old name" "new name"',
    "change": "change [name] [old phone] [new phone]",
    "phone": "phone [name]",
    "all": "all",
    "search": "search [name, phone or email]",

    # Email
    "add-email": "add-email [name] [email]",
    "change-email": "change-email [name] [new email]",
    "remove-email": "remove-email [name]",

    # Address
    "add-address": 'add-address "name" [address]',
    "change-address": 'change-address "name" [new address]',
    "remove-address": "remove-address [name]",

    # Birthdays
    "add-birthday": "add-birthday [name] [DD.MM.YYYY]",
    "change-birthday": "change-birthday [name] [DD.MM.YYYY]",
    "remove-birthday": "remove-birthday [name]",
    "show-birthday": "show-birthday [name]",
    "birthdays": "birthdays [days]",

    # Notes
    "add-note": "add-note [text]",
    "notes": "notes",
    "show-note": "show-note [id]",
    "find-note": "find-note [text]",
    "edit-note": "edit-note [id] [new text]",
    "delete-note": "delete-note [id]",

    # Tags
    "add-tag": "add-tag [id] [tag ...]",
    "remove-tag": "remove-tag [id] [tag]",
    "find-tag": "find-tag [tag]",
    "sort-notes": "sort-notes",

    # Contact links
    "link-note": "link-note [id] [name]",
    "unlink-note": "unlink-note [id]",
    "contact-notes": "contact-notes [name]",

    # Application
    "exit": "exit",
}


# Common phrases mapped to supported commands.
COMMAND_ALIASES = {
    "hi": "hello",
    "show all contacts": "all",
    "list contacts": "all",
    "add contact": "add",
    "create contact": "add",
    "delete contact": "remove",
    "remove contact": "remove",
    "rename contact": "change-name",
    "change phone": "change",
    "show phone": "phone",
    "find contact": "search",
    "search contacts": "search",
    "add email": "add-email",
    "change email": "change-email",
    "delete email": "remove-email",
    "add address": "add-address",
    "change address": "change-address",
    "delete address": "remove-address",
    "add birthday": "add-birthday",
    "change birthday": "change-birthday",
    "delete birthday": "remove-birthday",
    "show birthday": "show-birthday",
    "upcoming birthdays": "birthdays",
    "show birthdays": "birthdays",
    "create note": "add-note",
    "add note": "add-note",
    "show all notes": "notes",
    "list notes": "notes",
    "show note": "show-note",
    "search notes": "find-note",
    "find note": "find-note",
    "edit note": "edit-note",
    "delete note": "delete-note",
    "add tag": "add-tag",
    "remove tag": "remove-tag",
    "find tag": "find-tag",
    "sort notes": "sort-notes",
    "link note": "link-note",
    "unlink note": "unlink-note",
    "contact notes": "contact-notes",
    "quit": "exit",
    "close": "exit",
}


def suggest_commands(text):
    """Find commands matching phrases, prefixes or typing errors."""
    text = " ".join(text.lower().split())

    if not text:
        return []

    # Check common phrases first.
    if text in COMMAND_ALIASES:
        return [COMMAND_ALIASES[text]]

    first_word = text.split()[0]

    # Preserve valid commands followed by arguments.
    if first_word in COMMANDS:
        return [first_word]

    candidates = {**{key: key for key in COMMANDS}, **COMMAND_ALIASES}

    # Find matching prefixes.
    matches = [
        command
        for phrase, command in candidates.items()
        if phrase.startswith(text)
    ]

    # Find similar commands or phrases when no prefix matches.
    if not matches:
        closest = get_close_matches(
            text,
            candidates.keys(),
            n=5,
            cutoff=0.6,
        )
        matches = [candidates[phrase] for phrase in closest]

    # Check the command separately when arguments are present.
    if not matches:
        matches = get_close_matches(
            first_word,
            COMMANDS.keys(),
            n=3,
            cutoff=0.6,
        )

    # Remove duplicates and limit the number of suggestions.
    return list(dict.fromkeys(matches))[:5]
