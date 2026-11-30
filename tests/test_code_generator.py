
from compiler.lexer import Lexer
from compiler.parser import Parser
from compiler.semantic import SemanticAnalyzer
from compiler.tac_generator import TACGenerator
from compiler.code_generator import CodeGenerator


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

assert not lexer.get_errors(), lexer.get_errors()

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
tac_generator = TACGenerator()
instructions = tac_generator.generate(ast)

print("TAC GENERATION: SUCCESS")

# Step 5: Target Code Generation
code_generator = CodeGenerator()
python_code = code_generator.generate(instructions)

print("\nCODE GENERATION: SUCCESS")

print("\nGENERATED PYTHON CODE:")
print(python_code)
