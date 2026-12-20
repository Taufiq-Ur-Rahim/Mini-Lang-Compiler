
from enum import Enum, auto
from dataclasses import dataclass


class TokenType(Enum):
    # Program keywords
    START = auto()
    END = auto()
    LET = auto()
    PRINT = auto()

    # Identifiers and values
    IDENTIFIER = auto()
    NUMBER = auto()

    # Arithmetic operators
    PLUS = auto()
    MINUS = auto()
    MULTIPLY = auto()
    DIVIDE = auto()
    MODULO = auto()

    # Assignment operator
    ASSIGN = auto()

    # Parentheses
    LPAREN = auto()
    RPAREN = auto()

    # Statement separator
    NEWLINE = auto()

        # Comparison operators
    LESS_THAN = auto()
    GREATER_THAN = auto()
    LESS_EQUAL = auto()
    GREATER_EQUAL = auto()
    EQUAL = auto()
    NOT_EQUAL = auto()

    # Logical operators
    AND = auto()
    OR = auto()
    NOT = auto()

    # End of file
    EOF = auto()


@dataclass
class Token:
    type: TokenType
    value: str
    line: int
    column: int

    def __str__(self):
        return (
            f"Token({self.type.name}, '{self.value}', "
            f"Line={self.line}, Column={self.column})"
        )

    def __repr__(self):
        return self.__str__()
