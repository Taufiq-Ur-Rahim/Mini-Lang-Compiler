
from compiler.ast_nodes import (
    Program,
    LetStatement,
    PrintStatement,
    Number,
    Identifier,
    BinaryOperation,
    UnaryOperation
)


class TACGenerator:

    def __init__(self):
        self.instructions = []
        self.temp_count = 0

    # Generate temporary variable
    def new_temp(self):

        self.temp_count += 1

        return f"t{self.temp_count}"

    # Generate TAC for complete program
    def generate(self, program):

        if not isinstance(program, Program):
            raise Exception("Invalid AST program.")

        self.instructions = []
        self.temp_count = 0

        for statement in program.statements:
            self.generate_statement(statement)

        return self.instructions

    # Generate statement instructions
    def generate_statement(self, statement):

        if isinstance(statement, LetStatement):

            result = self.generate_expression(
                statement.expression
            )

            self.instructions.append(
                f"{statement.name} = {result}"
            )

        elif isinstance(statement, PrintStatement):

            result = self.generate_expression(
                statement.expression
            )

            self.instructions.append(
                f"PRINT {result}"
            )

        else:
            raise Exception("Unknown statement type.")

    # Generate expression instructions
    def generate_expression(self, expression):

        if isinstance(expression, Number):

            return str(expression.value)

        elif isinstance(expression, Identifier):

            return expression.name

        # Unary operations: +, -, NOT
        elif isinstance(expression, UnaryOperation):

            operand = self.generate_expression(
                expression.operand
            )

            temp = self.new_temp()

            if expression.operator == "NOT":

                self.instructions.append(
                    f"{temp} = NOT {operand}"
                )

            else:

                self.instructions.append(
                    f"{temp} = {expression.operator}{operand}"
                )

            return temp

        # Binary operations: arithmetic, comparison, logical
        elif isinstance(expression, BinaryOperation):

            left = self.generate_expression(
                expression.left
            )

            right = self.generate_expression(
                expression.right
            )

            temp = self.new_temp()

            self.instructions.append(
                f"{temp} = {left} {expression.operator} {right}"
            )

            return temp

        else:
            raise Exception("Invalid expression node.")

    # Display generated TAC
    def display(self):

        print("\n========== THREE ADDRESS CODE ==========")

        for instruction in self.instructions:
            print(instruction)

        print("========================================")
