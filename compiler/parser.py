from compiler.tokens import TokenType
from compiler.ast_nodes import (
Program,
LetStatement,
PrintStatement,
Number,
Identifier,
BinaryOperation,
UnaryOperation
)

class ParserError(Exception):
    def __init__(self, message, token):
        self.message = message
        self.line = token.line
        self.column = token.column

        super().__init__(
            f"Syntax Error at Line {self.line}, "
            f"Column {self.column}: {self.message}"
        )


class Parser:

    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0

    # Get current token
    def current_token(self):
        if self.position >= len(self.tokens):
            return self.tokens[-1]

        return self.tokens[self.position]

    # Move to next token
    def advance(self):
        token = self.current_token()

        if token.type != TokenType.EOF:
            self.position += 1

        return token

    # Check expected token
    def expect(self, token_type, message=None):
        token = self.current_token()

        if token.type != token_type:
            raise ParserError(
                message or f"Expected {token_type.name}, "
                           f"but found {token.type.name}.",
                token
            )

        return self.advance()

    # Skip empty lines
    def skip_newlines(self):
        while self.current_token().type == TokenType.NEWLINE:
            self.advance()

    # Main parser
    def parse(self):

        self.skip_newlines()

        # Program must start with START
        self.expect(
            TokenType.START,
            "Program must begin with START."
        )

        self.expect(
            TokenType.NEWLINE,
            "Expected a new line after START."
        )

        statements = []

        self.skip_newlines()

        # Parse statements until END
        while self.current_token().type not in (
            TokenType.END,
            TokenType.EOF
        ):

            statement = self.parse_statement()
            statements.append(statement)

            self.expect(
                TokenType.NEWLINE,
                "Expected a new line after statement."
            )

            self.skip_newlines()

        # Program must end with END
        self.expect(
            TokenType.END,
            "Program must end with END."
        )

        self.skip_newlines()

        # No tokens allowed after END
        self.expect(
            TokenType.EOF,
            "Unexpected content after END."
        )

        return Program(statements)

    # Parse LET and PRINT statements
    def parse_statement(self):

        token = self.current_token()

        if token.type == TokenType.LET:
            return self.parse_let_statement()

        elif token.type == TokenType.PRINT:
            return self.parse_print_statement()

        else:
            raise ParserError(
                "Expected LET or PRINT statement.",
                token
            )

    # LET variable = expression
    def parse_let_statement(self):

        self.expect(TokenType.LET)

        name = self.expect(
            TokenType.IDENTIFIER,
            "Expected variable name after LET."
        )

        self.expect(
            TokenType.ASSIGN,
            "Expected '=' after variable name."
        )

        expression = self.parse_expression()

        return LetStatement(name.value, expression)

    # PRINT expression
    def parse_print_statement(self):

        self.expect(TokenType.PRINT)

        expression = self.parse_expression()

        return PrintStatement(expression)
    # ---------------- EXPRESSION PARSING ----------------

    # OR has the lowest precedence
    def parse_expression(self):
        return self.parse_or()

    def parse_or(self):

        left = self.parse_and()

        while self.current_token().type == TokenType.OR:

            operator = self.advance().value
            right = self.parse_and()

            left = BinaryOperation(
                left,
                operator,
                right
            )

        return left

    def parse_and(self):

        left = self.parse_not()

        while self.current_token().type == TokenType.AND:

            operator = self.advance().value
            right = self.parse_not()

            left = BinaryOperation(
                left,
                operator,
                right
            )

        return left

    def parse_not(self):

        if self.current_token().type == TokenType.NOT:

            self.advance()

            operand = self.parse_not()

            return UnaryOperation("NOT", operand)

        return self.parse_equality()

    def parse_equality(self):

        left = self.parse_comparison()

        while self.current_token().type in (
            TokenType.EQUAL,
            TokenType.NOT_EQUAL
        ):

            operator = self.advance().value
            right = self.parse_comparison()

            left = BinaryOperation(
                left,
                operator,
                right
            )

        return left

    def parse_comparison(self):

        left = self.parse_addition()

        while self.current_token().type in (
            TokenType.LESS_THAN,
            TokenType.GREATER_THAN,
            TokenType.LESS_EQUAL,
            TokenType.GREATER_EQUAL
        ):

            operator = self.advance().value
            right = self.parse_addition()

            left = BinaryOperation(
                left,
                operator,
                right
            )

        return left

    # Addition and subtraction
    def parse_addition(self):

        left = self.parse_multiplication()

        while self.current_token().type in (
            TokenType.PLUS,
            TokenType.MINUS
        ):

            operator = self.advance().value
            right = self.parse_multiplication()

            left = BinaryOperation(
                left,
                operator,
                right
            )

        return left

    # Multiplication, division and modulo
    def parse_multiplication(self):

        left = self.parse_unary()

        while self.current_token().type in (
            TokenType.MULTIPLY,
            TokenType.DIVIDE,
            TokenType.MODULO
        ):

            operator = self.advance().value
            right = self.parse_unary()

            left = BinaryOperation(
                left,
                operator,
                right
            )

        return left

    # Unary plus and minus
    def parse_unary(self):

        if self.current_token().type in (
            TokenType.MINUS,
            TokenType.PLUS
        ):

            operator = self.advance().value
            operand = self.parse_unary()

            return UnaryOperation(
                operator,
                operand
            )

        return self.parse_primary()

    # Numbers, identifiers and parentheses
    def parse_primary(self):

        token = self.current_token()

        if token.type == TokenType.NUMBER:

            self.advance()

            return Number(
                float(token.value)
                if "." in token.value
                else int(token.value)
            )

        elif token.type == TokenType.IDENTIFIER:

            self.advance()
            return Identifier(token.value)

        elif token.type == TokenType.LPAREN:

            self.advance()

            expression = self.parse_expression()

            self.expect(
                TokenType.RPAREN,
                "Expected closing parenthesis ')'."
            )

            return expression

        else:

            raise ParserError(
                "Expected a number, variable, or expression.",
                token
            )