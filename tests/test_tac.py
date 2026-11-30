
from compiler.lexer import Lexer
from compiler.parser import Parser
from compiler.semantic import SemanticAnalyzer
from compiler.tac_generator import TACGenerator


source_code = """
START

LET x = 10
LET y = 20
LET result = x + y * 2

PRINT result
PRINT (10 + 5) * 2

END
"""

# Step 1: Lexer
lexer = Lexer(source_code)
tokens = lexer.tokenize()

if lexer.get_errors():
    print("LEXER ERROR:", lexer.get_errors())

else:
    print("LEXER: SUCCESS")

    # Step 2: Parser
    parser = Parser(tokens)
    ast = parser.parse()

    print("PARSER: SUCCESS")

    # Step 3: Semantic Analysis
    analyzer = SemanticAnalyzer()
    analyzer.analyze(ast)

    print("SEMANTIC ANALYSIS: SUCCESS")

    # Step 4: TAC Generation
    generator = TACGenerator()
    instructions = generator.generate(ast)

    print("\nTAC GENERATION: SUCCESS")

    generator.display()
