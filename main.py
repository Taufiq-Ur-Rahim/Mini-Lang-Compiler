
import sys
from pathlib import Path

from compiler.lexer import Lexer
from compiler.parser import Parser
from compiler.semantic import SemanticAnalyzer
from compiler.tac_generator import TACGenerator
from compiler.code_generator import CodeGenerator
from compiler.executor import Executor


def compile_program(source_code):

    print("\n========== MINI LANGUAGE COMPILER ==========")

    # PHASE 1: LEXICAL ANALYSIS
    print("\n[1] Lexical Analysis")

    lexer = Lexer(source_code)
    tokens = lexer.tokenize()

    if lexer.get_errors():
        print("LEXICAL ERRORS:")
        for error in lexer.get_errors():
            print(error)
        return False

    print("Lexical Analysis Successful!")

    # PHASE 2: SYNTAX ANALYSIS
    print("\n[2] Syntax Analysis")

    parser = Parser(tokens)
    ast = parser.parse()

    print("Syntax Analysis Successful!")

    # PHASE 3: SEMANTIC ANALYSIS
    print("\n[3] Semantic Analysis")

    analyzer = SemanticAnalyzer()
    symbol_table = analyzer.analyze(ast)

    print("Semantic Analysis Successful!")
    symbol_table.display()

    # PHASE 4: TAC GENERATION
    print("\n[4] Three Address Code Generation")

    tac_generator = TACGenerator()
    instructions = tac_generator.generate(ast)

    tac_generator.display()

    # PHASE 5: TARGET CODE GENERATION
    print("\n[5] Python Code Generation")

    code_generator = CodeGenerator()
    generated_code = code_generator.generate(instructions)

    print("\nGenerated Python Code:")
    print(generated_code)

    # PHASE 6: EXECUTION
    print("\n[6] Program Execution")

    executor = Executor()
    output = executor.execute(generated_code)

    executor.display()

    print("\n========== COMPILATION SUCCESSFUL ==========")

    return True


def main():

    if len(sys.argv) != 2:
        print("Usage: py main.py <source_file>")
        return

    file_path = Path(sys.argv[1])

    if not file_path.is_file():
        print(f"Error: File '{file_path}' not found.")
        return

    try:
        source_code = file_path.read_text(encoding="utf-8")
        compile_program(source_code)

    except Exception as error:
        print("\nCOMPILATION FAILED!")
        print(error)


if __name__ == "__main__":
    main()
