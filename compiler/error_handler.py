
from dataclasses import dataclass
from enum import Enum, auto


class ErrorType(Enum):
    LEXICAL = auto()
    SYNTAX = auto()
    SEMANTIC = auto()
    RUNTIME = auto()


@dataclass
class CompilerError:
    error_type: ErrorType
    message: str
    line: int
    column: int

    def __str__(self):
        return (
            f"{self.error_type.name} ERROR: {self.message}\n"
            f"Line: {self.line}, Column: {self.column}"
        )


class ErrorHandler:

    def __init__(self):
        self.errors = []

    def report(self, error_type, message, line, column):
        error = CompilerError(
            error_type,
            message,
            line,
            column
        )

        self.errors.append(error)
        return error

    def has_errors(self):
        return len(self.errors) > 0

    def get_errors(self):
        return self.errors

    def clear(self):
        self.errors.clear()

    def display_errors(self):
        for error in self.errors:
            print(error)
            print("-" * 40)
