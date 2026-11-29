"""Command parsing and input error handling."""

import shlex
from functools import wraps

from colorama import Fore


def input_error(func):
    """Convert command errors into user-friendly messages."""

    @wraps(func)
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError as error:
            return Fore.RED + f"Error: {error}"
        except (IndexError, KeyError):
            return Fore.RED + "Error: Invalid command arguments."

    return inner


def parse_input(user_input):
    """Separate commands and arguments while supporting quoted text."""
    parts = shlex.split(user_input)

    if not parts:
        return "", []

    return parts[0].lower(), parts[1:]
