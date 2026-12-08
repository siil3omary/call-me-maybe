import pytest

from src.grammar.primitives import (
    ParseState,
    check_number,
    check_string,
    check_boolean,
    check_null,
)


@pytest.mark.parametrize(
    "value, expected",
    [
        ("", ParseState.INCOMPLETE),
        ("-", ParseState.INCOMPLETE),
        ("0", ParseState.COMPLETE),
        ("42", ParseState.COMPLETE),
        ("-42", ParseState.COMPLETE),
        ("42.", ParseState.INCOMPLETE),
        ("42.5", ParseState.COMPLETE),
        ("1e", ParseState.INCOMPLETE),
        ("1e-", ParseState.INCOMPLETE),
        ("1e-2", ParseState.COMPLETE),
        ("023", ParseState.INVALID),
        ("+42", ParseState.INVALID),
        ("NaN", ParseState.INVALID),
        ("1.e2", ParseState.INVALID),
        ("1.2.3", ParseState.INVALID),
    ],
)
def test_number(value: str, expected: ParseState) -> None:
    """Verify JSON number grammar."""
    assert check_number(value) == expected


@pytest.mark.parametrize(
    "value, expected",
    [
        ("", ParseState.INCOMPLETE),
        ('"', ParseState.INCOMPLETE),
        ('""', ParseState.COMPLETE),
        ('"hello', ParseState.INCOMPLETE),
        ('"hello"', ParseState.COMPLETE),
        ("hello", ParseState.INVALID),
        ('"hello"x', ParseState.INVALID),
        (r'"\n"', ParseState.COMPLETE),
        (r'"\q"', ParseState.INVALID),
        (r'"\u00', ParseState.INCOMPLETE),
        (r'"\u0041"', ParseState.COMPLETE),
        (r'"hello\"', ParseState.INCOMPLETE),
        (r'"hello\"world"', ParseState.COMPLETE),
        ('"hello\nworld"', ParseState.INVALID),
    ],
)
def test_string(value: str, expected: ParseState) -> None:
    """Verify JSON string grammar."""
    assert check_string(value) == expected


@pytest.mark.parametrize(
    "value, expected",
    [
        ("", ParseState.INCOMPLETE),
        ("tru", ParseState.INCOMPLETE),
        ("true", ParseState.COMPLETE),
        ("false", ParseState.COMPLETE),
        ("TRUE", ParseState.INVALID),
        ("hello", ParseState.INVALID),
        ("truee", ParseState.INVALID),
    ],
)
def test_boolean(value: str, expected: ParseState) -> None:
    """Verify JSON boolean grammar."""
    assert check_boolean(value) == expected


@pytest.mark.parametrize(
    "value, expected",
    [
        ("", ParseState.INCOMPLETE),
        ("nu", ParseState.INCOMPLETE),
        ("null", ParseState.COMPLETE),
        ("NULL", ParseState.INVALID),
        ("nullx", ParseState.INVALID),
    ],
)
def test_null(value: str, expected: ParseState) -> None:
    """Verify JSON null grammar."""
    assert check_null(value) == expected