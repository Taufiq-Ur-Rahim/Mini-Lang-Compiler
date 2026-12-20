
from compiler.tokens import Token, TokenType
from compiler.error_handler import ErrorHandler, ErrorType


class Lexer:

    KEYWORDS = {
         "START": TokenType.START,
        "END": TokenType.END,
        "LET": TokenType.LET,
        "PRINT": TokenType.PRINT,
        "AND": TokenType.AND,
        "OR": TokenType.OR,
        "NOT": TokenType.NOT
      
    }

    SINGLE_CHAR_TOKENS = {
             "+": TokenType.PLUS,
        "-": TokenType.MINUS,
        "*": TokenType.MULTIPLY,
        "/": TokenType.DIVIDE,
        "%": TokenType.MODULO,
        "=": TokenType.ASSIGN,
        "<": TokenType.LESS_THAN,
        ">": TokenType.GREATER_THAN,
        "(": TokenType.LPAREN,
        ")": TokenType.RPAREN
    }

    def __init__(self, source_code):
        self.source = source_code
        self.position = 0
        self.line = 1
        self.column = 1

        self.tokens = []
        self.error_handler = ErrorHandler()

    def current_char(self):
        if self.position >= len(self.source):
            return None

        return self.source[self.position]

    def peek(self):
        next_position = self.position + 1

        if next_position >= len(self.source):
            return None

        return self.source[next_position]

    def advance(self):
        char = self.current_char()

        if char is None:
            return None

        self.position += 1

        if char == "\n":
            self.line += 1
            self.column = 1
        else:
            self.column += 1

        return char

    def add_token(self, token_type, value, line, column):
        token = Token(token_type, value, line, column)
        self.tokens.append(token)

    def skip_comment(self):
        while self.current_char() is not None:
            if self.current_char() == "\n":
                break

            self.advance()

    def scan_identifier(self):
        start_line = self.line
        start_column = self.column

        identifier = ""

        while self.current_char() is not None:
            char = self.current_char()

            if char.isalnum() or char == "_":
                identifier += self.advance()
            else:
                break

        token_type = self.KEYWORDS.get(
            identifier,
            TokenType.IDENTIFIER
        )

        self.add_token(
            token_type,
            identifier,
            start_line,
            start_column
        )

    def scan_number(self):
        start_line = self.line
        start_column = self.column

        number = ""
        decimal_count = 0

        while self.current_char() is not None:
            char = self.current_char()

            if char.isdigit():
                number += self.advance()

            elif char == "." and decimal_count == 0:
                decimal_count += 1
                number += self.advance()

                if (
                    self.current_char() is None
                    or not self.current_char().isdigit()
                ):
                    self.error_handler.report(
                        ErrorType.LEXICAL,
                        "Invalid decimal number.",
                        start_line,
                        start_column
                    )
                    return

            else:
                break

        self.add_token(
            TokenType.NUMBER,
            number,
            start_line,
            start_column
        )

    def tokenize(self):

        while self.current_char() is not None:

            char = self.current_char()

            # Ignore spaces and tabs
            if char in " \t\r":
                self.advance()
                continue

            # Generate NEWLINE token
            if char == "\n":
                line = self.line
                column = self.column

                self.advance()

                self.add_token(
                    TokenType.NEWLINE,
                    "\\n",
                    line,
                    column
                )
                continue

            # Ignore single-line comments
            if char == "#":
                self.skip_comment()
                continue

            # Identifier or keyword
            if char.isalpha() or char == "_":
                self.scan_identifier()
                continue

            # Number
            if char.isdigit():
                self.scan_number()
                continue

                       # Two-character comparison operators
            if char in "<>!=" and self.peek() == "=":

                line = self.line
                column = self.column

                operator = self.advance() + self.advance()

                operator_types = {
                    "<=": TokenType.LESS_EQUAL,
                    ">=": TokenType.GREATER_EQUAL,
                    "==": TokenType.EQUAL,
                    "!=": TokenType.NOT_EQUAL
                }

                self.add_token(
                    operator_types[operator],
                    operator,
                    line,
                    column
                )
                continue

            # Single-character operators and parentheses
            if char in self.SINGLE_CHAR_TOKENS:

                line = self.line
                column = self.column

                token_type = self.SINGLE_CHAR_TOKENS[char]

                self.advance()

                self.add_token(
                    token_type,
                    char,
                    line,
                    column
                )
                continue

            # Invalid character
            line = self.line
            column = self.column

            self.error_handler.report(
                ErrorType.LEXICAL,
                f"Invalid character '{char}'.",
                line,
                column
            )

            self.advance()

        # Add final newline if the source does not end with one
        if (
            self.tokens
            and self.tokens[-1].type != TokenType.NEWLINE
        ):
            self.add_token(
                TokenType.NEWLINE,
                "\\n",
                self.line,
                self.column
            )

        # Add EOF token
        self.add_token(
            TokenType.EOF,
            "",
            self.line,
            self.column
        )

        return self.tokens

    def get_errors(self):
        return self.error_handler.get_errors()
