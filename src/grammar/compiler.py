"""Schema-to-grammar compiler for constrained function calling."""


from enum import Enum

from pydantic import BaseModel

from src.grammar.primitives import ParseState

class RuleType(Enum):
    """Represent supported grammar rule types."""

    LITERAL = "literal"
    STRING = "string"
    NUMBER = "number"
    INTEGER = "integer"
    BOOLEAN = "boolean"
    NULL = "null"


class GrammarRule(BaseModel):
    """Represent a single grammar rule."""

    kind: RuleType
    value: str = ""



def check_literal(text: str, expected: str) -> ParseState:
    """Check a prefix against an expected literal."""
    if text == expected:
        return ParseState.COMPLETE

    if expected.startswith(text):
        return ParseState.INCOMPLETE

    return ParseState.INVALID
