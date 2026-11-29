"""Command handlers for notes, tags and contact links."""

from colorama import Fore

from notes import Note, NoteError, Notebook, normalize_tag
from utils import input_error


def parse_id(value: str) -> int:
    """Accept note IDs with or without the '#' prefix."""
    value = value.lstrip("#")

    if not value.isdigit():
        raise NoteError(f"Note id must be a number, got: '{value}'.")

    return int(value)


def format_notes(notes: list[Note], empty_message: str) -> str:
    if not notes:
        return Fore.YELLOW + empty_message

    return "\n".join(str(note) for note in notes)


# Note management


@input_error
def add_note(args, book, notebook: Notebook) -> str:
    if not args:
        raise NoteError("Usage: add-note [text]")

    note = notebook.add_note(" ".join(args))

    return Fore.GREEN + f"Note #{note.id} added."


@input_error
def show_notes(args, book, notebook: Notebook) -> str:
    if args:
        raise NoteError("Usage: notes")

    return format_notes(list(notebook.values()), "No notes yet.")


@input_error
def show_note(args, book, notebook: Notebook) -> str:
    if len(args) != 1:
        raise NoteError("Usage: show-note [id]")

    note = notebook.get_note(parse_id(args[0]))
    created = note.created.strftime("%d.%m.%Y %H:%M")
    updated = note.updated.strftime("%d.%m.%Y %H:%M")

    return f"{note}\ncreated: {created}, updated: {updated}"


@input_error
def find_note(args, book, notebook: Notebook) -> str:
    if not args:
        raise NoteError("Usage: find-note [text]")

    query = " ".join(args)

    return format_notes(
        notebook.search(query),
        f"Nothing found for '{query}'.",
    )


@input_error
def edit_note(args, book, notebook: Notebook) -> str:
    if len(args) < 2:
        raise NoteError("Usage: edit-note [id] [new text]")

    note = notebook.edit_note(parse_id(args[0]), " ".join(args[1:]))

    return Fore.GREEN + f"Note #{note.id} updated."


@input_error
def delete_note(args, book, notebook: Notebook) -> str:
    if len(args) != 1:
        raise NoteError("Usage: delete-note [id]")

    note_id = parse_id(args[0])
    notebook.delete_note(note_id)

    return Fore.GREEN + f"Note #{note_id} deleted."


# Tag management


@input_error
def add_tag(args, book, notebook: Notebook) -> str:
    if len(args) < 2:
        raise NoteError("Usage: add-tag [id] [tag ...]")

    note = notebook.get_note(parse_id(args[0]))

    # Validate all tags before modifying the note.
    tags = [normalize_tag(tag) for tag in args[1:]]
    note.tags.update(tags)

    return (
        Fore.GREEN
        + f"Tags of note #{note.id}: "
        + ", ".join(sorted(note.tags))
    )


@input_error
def remove_tag(args, book, notebook: Notebook) -> str:
    if len(args) != 2:
        raise NoteError("Usage: remove-tag [id] [tag]")

    note = notebook.get_note(parse_id(args[0]))
    note.remove_tag(args[1])

    return Fore.GREEN + f"Tag removed from note #{note.id}."


@input_error
def find_tag(args, book, notebook: Notebook) -> str:
    if len(args) != 1:
        raise NoteError("Usage: find-tag [tag]")

    return format_notes(
        notebook.find_by_tag(args[0]),
        f"No notes with tag '{args[0]}'.",
    )


@input_error
def sort_notes(args, book, notebook: Notebook) -> str:
    if args:
        raise NoteError("Usage: sort-notes")

    groups = notebook.group_by_tags()

    if not groups:
        return Fore.YELLOW + "No notes yet."

    # Display notes grouped by their tags.
    lines = []

    for tag, notes in groups.items():
        title = f"#{tag}" if tag else "(no tags)"
        lines.append(Fore.CYAN + title)
        lines.extend(f"  {note}" for note in notes)

    return "\n".join(lines)


# Contact links


@input_error
def link_note(args, book, notebook: Notebook) -> str:
    if len(args) < 2:
        raise NoteError("Usage: link-note [id] [contact name]")

    note_id = parse_id(args[0])
    name = " ".join(args[1:]).strip()

    if not name:
        raise NoteError("Usage: link-note [id] [contact name]")

    # Ensure the contact exists before linking a note.
    if book.find(name) is None:
        raise NoteError(f"Contact '{name}' not found.")

    notebook.link_contact(note_id, name)

    return Fore.GREEN + f"Note #{note_id} linked to {name}."


@input_error
def unlink_note(args, book, notebook: Notebook) -> str:
    if len(args) != 1:
        raise NoteError("Usage: unlink-note [id]")

    note = notebook.unlink_contact(parse_id(args[0]))

    return Fore.GREEN + f"Note #{note.id} unlinked."


@input_error
def contact_notes(args, book, notebook: Notebook) -> str:
    if not args:
        raise NoteError("Usage: contact-notes [contact name]")

    name = " ".join(args).strip()

    if book.find(name) is None:
        raise NoteError(f"Contact '{name}' not found.")

    return format_notes(
        notebook.notes_for_contact(name),
        f"{name} has no notes.",
    )


# Map command names to their handlers.
NOTE_COMMANDS = {
    "add-note": add_note,
    "notes": show_notes,
    "show-note": show_note,
    "find-note": find_note,
    "edit-note": edit_note,
    "delete-note": delete_note,
    "add-tag": add_tag,
    "remove-tag": remove_tag,
    "find-tag": find_tag,
    "sort-notes": sort_notes,
    "link-note": link_note,
    "unlink-note": unlink_note,
    "contact-notes": contact_notes,
}
