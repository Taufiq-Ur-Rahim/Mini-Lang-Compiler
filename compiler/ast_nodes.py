
class Program:
    def __init__(self, statements):
        self.statements = statements


class LetStatement:
    def __init__(self, name, expression):
        self.name = name
        self.expression = expression


class PrintStatement:
    def __init__(self, expression):
        self.expression = expression


class Number:
    def __init__(self, value):
        self.value = value


class Identifier:
    def __init__(self, name):
        self.name = name


class BinaryOperation:
    def __init__(self, left, operator, right):
        self.left = left
        self.operator = operator
        self.right = right


class UnaryOperation:
    def __init__(self, operator, operand):
        self.operator = operator
        self.operand = operand
