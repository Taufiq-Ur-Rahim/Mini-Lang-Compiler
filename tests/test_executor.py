
from compiler.lexer import Lexer
from compiler.parser import Parser
from compiler.semantic import SemanticAnalyzer
from compiler.tac_generator import TACGenerator
from compiler.code_generator import CodeGenerator
from compiler.executor import Executor


source_code = """
START

LET x = 10
LET y = 20
LET result = x + y * 2

PRINT result
PRINT (10 + 5) * 2

END
"""

# Lexer
lexer = Lexer(source_code)
tokens = lexer.tokenize()

assert not lexer.get_errors(), lexer.get_errors()

print("LEXER: SUCCESS")

# Parser
parser = Parser(tokens)
ast = parser.parse()

print("PARSER: SUCCESS")

# Semantic Analysis
analyzer = SemanticAnalyzer()
analyzer.analyze(ast)

print("SEMANTIC ANALYSIS: SUCCESS")

# TAC Generation
tac_generator = TACGenerator()
instructions = tac_generator.generate(ast)

print("TAC GENERATION: SUCCESS")

# Code Generation
code_generator = CodeGenerator()
generated_code = code_generator.generate(instructions)

print("CODE GENERATION: SUCCESS")

# Execution
executor = Executor()
output = executor.execute(generated_code)

print("\nEXECUTION: SUCCESS")

executor.display()

# Verify expected results
assert output == ["50", "30"], (
    f"Unexpected output: {output}"
)

print("\nALL TESTS PASSED!")
