from src.grammar.compiler import check_literal
from src.grammar.primitives import ParseState


def test_literal() -> None:
    """Verify literal prefix validation."""
    assert check_literal("", "hello") == ParseState.INCOMPLETE
    assert check_literal("he", "hello") == ParseState.INCOMPLETE
    assert check_literal("hello", "hello") == ParseState.COMPLETE
    assert check_literal("hi", "hello") == ParseState.INVALID
    assert check_literal("helloo", "hello") == ParseState.INVALID
    assert check_literal("", "") == ParseState.COMPLETE