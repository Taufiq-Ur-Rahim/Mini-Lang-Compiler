
from compiler.lexer import Lexer
from compiler.parser import Parser
from compiler.semantic import SemanticAnalyzer


def run_test(source_code):

    print("\n================================")

    try:
        lexer = Lexer(source_code)
        tokens = lexer.tokenize()

        if lexer.get_errors():
            print("LEXER ERROR:", lexer.get_errors())
            return

        parser = Parser(tokens)
        ast = parser.parse()

        analyzer = SemanticAnalyzer()
        symbol_table = analyzer.analyze(ast)

        print("SEMANTIC ANALYSIS: SUCCESS")
        symbol_table.display()

    except Exception as error:
        print("ERROR:", error)


# TEST 1: Valid program
print("TEST 1: Valid program")

run_test("""
START
LET x = 10
LET y = 20
LET result = x + y * 2
PRINT result
END
""")


# TEST 2: Duplicate declaration
print("\nTEST 2: Duplicate variable")

run_test("""
START
LET x = 10
LET x = 20
END
""")


# TEST 3: Undeclared variable
print("\nTEST 3: Undeclared variable")

run_test("""
START
LET x = 10
PRINT y
END
""")


# TEST 4: Division by zero
print("\nTEST 4: Division by zero")

run_test("""
START
LET x = 10 / 0
END
""")
