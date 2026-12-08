"""Primitive grammar building blocks (JSON literals, strings, numbers, etc.)."""


from enum import Enum

class ParseState(Enum):
    INVALID = 0
    INCOMPLETE = 1
    COMPLETE = 2


def check_boolean(value: str) -> ParseState:
    if value in ("true", "false"):
        return ParseState.COMPLETE

    if "true".startswith(value) or "false".startswith(value):
        return ParseState.INCOMPLETE

    return ParseState.INVALID
def check_null(value: str) -> ParseState:
    if value == "null":
        return ParseState.COMPLETE

    if "null".startswith(value):
        return ParseState.INCOMPLETE

    return ParseState.INVALID

def check_number(value: str) -> ParseState:
    n = len(value)
    i = 0

    if n == 0:
        return ParseState.INCOMPLETE

    # Optional negative sign
    if value[i] == "-":
        i += 1

    if i == n:
        return ParseState.INCOMPLETE

    # Integer part
    if value[i] == "0":
        i += 1
    elif value[i] in "123456789":
        while i < n and value[i] in "0123456789":
            i += 1
    else:
        return ParseState.INVALID

    # Decimal part
    if i < n and value[i] == ".":
        i += 1

        if i == n:
            return ParseState.INCOMPLETE

        if value[i] not in "0123456789":
            return ParseState.INVALID

        while i < n and value[i] in "0123456789":
            i += 1

    # Exponent part
    if i < n and value[i] in "eE":
        i += 1

        if i < n and value[i] in "+-":
            i += 1

        if i == n:
            return ParseState.INCOMPLETE

        if value[i] not in "0123456789":
            return ParseState.INVALID

        while i < n and value[i] in "0123456789":
            i += 1

    if i != n:
        return ParseState.INVALID

    return ParseState.COMPLETE

def check_string(value: str) -> ParseState:
    if not value:
        return ParseState.INCOMPLETE

    if value[0] != '"':
        return ParseState.INVALID

    i = 1
    n = len(value)

    while i < n:
        char = value[i]

        # Closing quote
        if char == '"':
            if i == n - 1:
                return ParseState.COMPLETE
            return ParseState.INVALID

        # Invalid control characters
        if ord(char) < 32:
            return ParseState.INVALID

        # Escape sequences
        if char == "\\":
            i += 1

            if i == n:
                return ParseState.INCOMPLETE

            if value[i] == "u":
                for _ in range(4):
                    i += 1

                    if i == n:
                        return ParseState.INCOMPLETE

                    if value[i] not in "0123456789abcdefABCDEF":
                        return ParseState.INVALID

            elif value[i] not in '"\\/bfnrt':
                return ParseState.INVALID

        i += 1

    return ParseState.INCOMPLETE
