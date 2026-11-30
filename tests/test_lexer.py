
from compiler.lexer import Lexer


source_code = """
START

LET x = 10
LET y = 20

# Addition
PRINT x + y

END
"""

lexer = Lexer(source_code)

tokens = lexer.tokenize()

print("========== GENERATED TOKENS ==========")

for token in tokens:
    print(token)

print("\n========== LEXICAL ERRORS ==========")

errors = lexer.get_errors()

if errors:
    for error in errors:
        print(error)
else:
    print("No lexical errors found.")
