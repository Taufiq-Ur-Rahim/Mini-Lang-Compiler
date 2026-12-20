
from compiler.ast_nodes import (
    Program,
    LetStatement,
    PrintStatement,
    Number,
    Identifier,
    BinaryOperation,
    UnaryOperation
)

from compiler.symbol_table import SymbolTable


class SemanticError(Exception):
    pass


class SemanticAnalyzer:

    def __init__(self):
        self.symbol_table = SymbolTable()

    # Analyze complete program
    def analyze(self, program):

        if not isinstance(program, Program):
            raise SemanticError("Invalid program AST.")

        for statement in program.statements:
            self.analyze_statement(statement)

        return self.symbol_table

    # Analyze statements
    def analyze_statement(self, statement):

        if isinstance(statement, LetStatement):

            name = statement.name

            if self.symbol_table.exists(name):
                raise SemanticError(
                    f"Variable '{name}' is already declared."
                )

            value = self.evaluate_expression(
                statement.expression
            )

            self.symbol_table.declare(name, value)

        elif isinstance(statement, PrintStatement):

            self.evaluate_expression(
                statement.expression
            )

        else:
            raise SemanticError(
                "Unknown statement type."
            )

       # Evaluate expressions
    def evaluate_expression(self, expression):

        if isinstance(expression, Number):
            return expression.value

        elif isinstance(expression, Identifier):

            if not self.symbol_table.exists(expression.name):
                raise SemanticError(
                    f"Variable '{expression.name}' is not declared."
                )

            return self.symbol_table.lookup(expression.name)

        elif isinstance(expression, UnaryOperation):

            value = self.evaluate_expression(expression.operand)

            if expression.operator == "-":
                return -value

            elif expression.operator == "+":
                return +value

            elif expression.operator == "NOT":

                if not isinstance(value, bool):
                    raise SemanticError(
                        "NOT requires a Boolean value."
                    )

                return not value

            raise SemanticError(
                f"Invalid unary operator '{expression.operator}'."
            )

        elif isinstance(expression, BinaryOperation):

            left = self.evaluate_expression(expression.left)
            right = self.evaluate_expression(expression.right)

            # Arithmetic operators
            if expression.operator == "+":
                return left + right

            elif expression.operator == "-":
                return left - right

            elif expression.operator == "*":
                return left * right

            elif expression.operator == "/":

                if right == 0:
                    raise SemanticError("Division by zero.")

                return left / right

            elif expression.operator == "%":

                if right == 0:
                    raise SemanticError("Modulo by zero.")

                return left % right

            # Comparison operators
            elif expression.operator == "<":
                return left < right

            elif expression.operator == ">":
                return left > right

            elif expression.operator == "<=":
                return left <= right

            elif expression.operator == ">=":
                return left >= right

            elif expression.operator == "==":
                return left == right

            elif expression.operator == "!=":
                return left != right

            # Logical operators
            elif expression.operator in ("AND", "OR"):

                if not isinstance(left, bool) or not isinstance(right, bool):
                    raise SemanticError(
                        f"{expression.operator} requires Boolean operands."
                    )

                if expression.operator == "AND":
                    return left and right

                return left or right

            raise SemanticError(
                f"Invalid operator '{expression.operator}'."
            )

        else:
            raise SemanticError("Invalid expression.")