
from compiler.lexer import Lexer
from compiler.parser import Parser


source_code = """
START

LET x = 10
LET y = 20
LET result = x + y * 2

PRINT result
PRINT (10 + 5) * 2

END
"""

# Step 1: Lexical analysis
lexer = Lexer(source_code)
tokens = lexer.tokenize()

# Check lexer errors
if lexer.get_errors():
    print("LEXER ERRORS:")
    for error in lexer.get_errors():
        print(error)

else:
    print("LEXER: SUCCESS")

    # Step 2: Syntax analysis
    try:
        parser = Parser(tokens)
        ast = parser.parse()

        print("\nPARSER: SUCCESS")
        print("\nGENERATED AST:")
        print(ast.__dict__)

        for statement in ast.statements:
            print(statement.__dict__)

    except Exception as error:
        print("\nPARSER ERROR:")
        print(error)
