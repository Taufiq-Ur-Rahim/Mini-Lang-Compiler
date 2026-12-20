# NexLang: Interactive Mini Compiler and Code Visualization System

NexLang is an educational mini-language compiler developed using Python. It demonstrates the major phases of compiler construction through a modular compiler backend and a beginner-friendly graphical IDE.

The project allows users to write programs in a simple custom language, compile them, inspect tokens and syntax trees, view the symbol table and intermediate code, and execute the resulting program.

## 1. Project Objectives

The main objectives of NexLang are:

- Design a simple programming language with easy-to-understand keywords.
- Implement lexical analysis and syntax analysis.
- Construct an Abstract Syntax Tree (AST).
- Perform semantic analysis and variable validation.
- Maintain a symbol table.
- Generate Three-Address Code (TAC).
- Convert intermediate code into Python code.
- Execute generated code and display its output.
- Provide a graphical IDE for learning and visualizing compiler phases.

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Compiler implementation |
| CustomTkinter | Modern graphical user interface |
| Tkinter | Text widgets and GUI components |
| Regular Expressions | Syntax highlighting |
| Graphviz | Listed dependency for possible graphical visualization |
| Pytest | Testing framework dependency |
| Git and GitHub | Version control and project hosting |

## 3. NexLang Programming Language

NexLang uses simple, keyword-based syntax.

### Supported Keywords

| Keyword | Purpose |
|---|---|
| `START` | Marks the beginning of a program |
| `END` | Marks the end of a program |
| `LET` | Declares a variable and assigns a value |
| `PRINT` | Displays an expression or variable |

### Supported Operations

- Variable declarations
- Integer and decimal numbers
- Addition (`+`)
- Subtraction (`-`)
- Multiplication (`*`)
- Division (`/`)
- Modulo (`%`)
- Unary plus and minus
- Parentheses
- Single-line comments beginning with `#`

### Example Program

```text
START

# Variable declarations
LET x = 10
LET y = 20

# Arithmetic operations
LET sum = x + y
LET product = x * y
LET result = sum + product / 2

# Display results
PRINT x
PRINT y
PRINT sum
PRINT product
PRINT result

END
```

Expected output:

```text
10
20
30
200
130.0
```

## 4. Project Directory Structure

```text
Mini-Lang-Compiler/
│
├── compiler/
│   ├── __init__.py
│   ├── lexer.py
│   ├── tokens.py
│   ├── parser.py
│   ├── ast_nodes.py
│   ├── semantic.py
│   ├── symbol_table.py
│   ├── tac_generator.py
│   ├── code_generator.py
│   ├── executor.py
│   └── error_handler.py
│
├── gui/
│   ├── __init__.py
│   ├── main_window.py
│   ├── editor.py
│   ├── toolbar.py
│   ├── output_panel.py
│   ├── token_viewer.py
│   ├── tree_viewer.py
│   ├── symbol_table_viewer.py
│   └── tac_viewer.py
│
├── examples/
│   └── arithmetic.mini
│
├── tests/
│   ├── test_lexer.py
│   ├── test_parser.py
│   ├── test_semantic.py
│   ├── test_tac.py
│   └── test_executor.py
│
├── main.py
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## 5. Explanation of Every Important File

### A. Compiler Backend

The `compiler/` directory contains the core compiler implementation. Each file performs a separate responsibility in the compilation process.

#### 1. `compiler/__init__.py`

Initializes the compiler directory as a Python package. It allows modules to be imported using statements such as:

```python
from compiler.lexer import Lexer
```

#### 2. `compiler/tokens.py`

Defines the token types used by the compiler.

It contains:

- `TokenType`: An enumeration of all supported token categories.
- `Token`: A data class that stores information about each token.

Every token contains:

- Token type
- Token value
- Line number
- Column number

For example:

```text
Token(LET, 'LET', Line=2, Column=1)
Token(IDENTIFIER, 'x', Line=2, Column=5)
Token(ASSIGN, '=', Line=2, Column=7)
Token(NUMBER, '10', Line=2, Column=9)
```

**Purpose:** Provides a standard representation of tokens for the lexer and parser.

#### 3. `compiler/lexer.py`

Implements the lexical analyzer.

The lexer reads the source code character by character and groups characters into meaningful tokens.

Its responsibilities include:

- Recognizing keywords.
- Recognizing identifiers.
- Recognizing numbers.
- Recognizing arithmetic operators.
- Recognizing parentheses.
- Handling whitespace and comments.
- Tracking line and column positions.
- Detecting invalid characters.

Important methods:

| Method | Responsibility |
|---|---|
| `current_char()` | Returns the current character |
| `peek()` | Looks at the next character |
| `advance()` | Moves to the next character |
| `scan_identifier()` | Recognizes keywords and identifiers |
| `scan_number()` | Recognizes numeric values |
| `skip_comment()` | Skips comments |
| `tokenize()` | Performs lexical analysis |
| `get_errors()` | Returns lexical errors |

**Purpose:** Converts source code into a sequence of tokens.

#### 4. `compiler/ast_nodes.py`

Defines the Abstract Syntax Tree node classes.

The AST represents the logical structure of a program rather than its original character sequence.

It contains:

| Class | Responsibility |
|---|---|
| `Program` | Stores all program statements |
| `LetStatement` | Represents variable declarations |
| `PrintStatement` | Represents print statements |
| `Number` | Represents numeric values |
| `Identifier` | Represents variable names |
| `BinaryOperation` | Represents operations involving two operands |
| `UnaryOperation` | Represents unary operations |

For example:

```text
LET result = x + y * 2
```

The AST represents the multiplication as a nested operation inside the addition, preserving operator precedence.

**Purpose:** Provides a structured representation of the source program for later compiler phases.

#### 5. `compiler/parser.py`

Implements the syntax analyzer using recursive-descent parsing.

It receives tokens from the lexer and checks whether they follow the NexLang grammar.

Its responsibilities include:

- Checking that a program begins with `START`.
- Checking that a program ends with `END`.
- Parsing `LET` statements.
- Parsing `PRINT` statements.
- Parsing arithmetic expressions.
- Handling operator precedence.
- Handling parentheses.
- Constructing AST nodes.
- Reporting syntax errors with line and column information.

Important methods:

| Method | Responsibility |
|---|---|
| `current_token()` | Gets the current token |
| `advance()` | Moves to the next token |
| `expect()` | Checks whether an expected token exists |
| `skip_newlines()` | Skips empty lines |
| `parse()` | Parses the complete program |
| `parse_statement()` | Parses a statement |
| `parse_let_statement()` | Parses variable declarations |
| `parse_print_statement()` | Parses print statements |
| `parse_expression()` | Parses expressions |
| `parse_addition()` | Handles addition and subtraction |
| `parse_multiplication()` | Handles multiplication, division and modulo |
| `parse_unary()` | Handles unary operators |
| `parse_primary()` | Handles numbers, identifiers and parentheses |

**Purpose:** Checks program structure and creates the Abstract Syntax Tree.

#### 6. `compiler/symbol_table.py`

Implements the symbol table.

The symbol table stores declared variable names and their associated values.

It uses a Python dictionary internally.

Example:

```python
{
    "x": 10,
    "y": 20,
    "sum": 30
}
```

Important methods:

| Method | Responsibility |
|---|---|
| `declare()` | Adds a variable |
| `exists()` | Checks whether a variable exists |
| `lookup()` | Retrieves a variable value |
| `update()` | Updates an existing variable |
| `display()` | Displays stored variables |

**Purpose:** Maintains information about variables during semantic analysis.

#### 7. `compiler/semantic.py`

Implements semantic analysis.

It checks whether the program makes logical sense according to the language rules.

Its responsibilities include:

- Detecting duplicate variable declarations.
- Detecting undeclared variables.
- Evaluating expressions.
- Checking arithmetic operations.
- Detecting division by zero.
- Detecting modulo by zero.
- Validating supported AST node types.

For example:

```text
START
LET x = 10
PRINT y
END
```

The compiler reports an error because `y` has not been declared.

**Purpose:** Prevents semantically invalid programs from continuing through the compilation pipeline.

Note: The current semantic analyzer evaluates expressions using stored variable values. It is not a separate static type checker.

#### 8. `compiler/error_handler.py`

Provides a common structure for compiler errors.

It defines error categories:

- `LEXICAL`
- `SYNTAX`
- `SEMANTIC`
- `RUNTIME`

It also defines:

- `CompilerError`: Stores error information.
- `ErrorHandler`: Collects, retrieves, clears and displays errors.

Each error can contain its type, message, line and column.

**Purpose:** Provides a consistent error representation for the compiler.

#### 9. `compiler/tac_generator.py`

Implements Three-Address Code generation.

TAC is an intermediate representation that breaks complex expressions into smaller instructions.

For example:

```text
LET result = x + y * 2
PRINT result
```

Can produce:

```text
t1 = y * 2
t2 = x + t1
result = t2
PRINT result
```

Here:

- `t1` stores the multiplication result.
- `t2` stores the addition result.
- `result` stores the final value.
- `PRINT` represents the output instruction.

Important methods:

| Method | Responsibility |
|---|---|
| `new_temp()` | Creates temporary variable names |
| `generate()` | Generates TAC for the program |
| `generate_statement()` | Generates instructions for statements |
| `generate_expression()` | Generates instructions for expressions |
| `display()` | Displays generated TAC |

**Purpose:** Converts the AST into a simpler intermediate representation.

#### 10. `compiler/code_generator.py`

Implements target-code generation.

In the current project, the target language is Python.

It converts TAC instructions into Python statements.

Example:

TAC:

```text
x = 10
t1 = x + 20
PRINT t1
```

Generated Python:

```python
x = 10
t1 = x + 20
print(t1)
```

**Purpose:** Converts intermediate code into executable Python code.

#### 11. `compiler/executor.py`

Executes the generated Python code.

It uses Python's `exec()` function with a restricted execution environment that provides a custom `print()` function.

The custom print function captures program output in a list instead of printing directly to the terminal.

Important methods:

- `execute()`: Executes generated Python code.
- `display()`: Displays captured output.

**Purpose:** Runs the generated program and collects its output.

---

### B. Graphical User Interface

The `gui/` directory contains the graphical IDE built using CustomTkinter.

It allows beginners to write and execute NexLang programs without using terminal commands.

#### 1. `gui/__init__.py`

Initializes the GUI directory as a Python package.

#### 2. `gui/main_window.py`

This is the main GUI controller and application entry point.

It creates the main NexLang IDE window and connects all GUI components with the compiler backend.

Its responsibilities include:

- Creating the main application window.
- Configuring the dark theme.
- Creating the toolbar.
- Creating the code editor.
- Creating compiler visualization tabs.
- Creating the output panel.
- Handling New, Open and Save operations.
- Running the compiler when the Run button is clicked.
- Sending source code to each compiler phase.
- Updating the token viewer, syntax tree, symbol table and TAC viewer.
- Displaying compiler output and errors.

The main method responsible for compilation is:

```python
run_compiler()
```

**Purpose:** Connects the frontend with the backend and controls the complete compilation process.

#### 3. `gui/editor.py`

Implements the code editor.

Its features include:

- Writing NexLang programs.
- Displaying line numbers.
- Highlighting keywords.
- Highlighting numeric values.
- Highlighting strings.
- Highlighting comments.
- Retrieving and updating source code.

**Purpose:** Provides the area where users write and edit NexLang programs.

#### 4. `gui/toolbar.py`

Implements the IDE toolbar.

It provides four main buttons:

| Button | Function |
|---|---|
| New | Creates a new source file |
| Open | Opens an existing source file |
| Save | Saves the current program |
| Run | Starts the compiler |

The toolbar receives callback functions from `main_window.py`.

**Purpose:** Provides easy access to common IDE operations.

#### 5. `gui/token_viewer.py`

Displays the tokens generated by lexical analysis.

It uses a table containing:

- Token type
- Token value
- Line number
- Column number

**Purpose:** Helps users understand how source code is divided into tokens.

#### 6. `gui/tree_viewer.py`

Displays the Abstract Syntax Tree.

It recursively examines AST objects and displays their attributes as a hierarchical tree.

For example:

```text
Program
└── statements
    ├── LetStatement
    │   ├── name: x
    │   └── expression: Number
    │       └── value: 10
    └── PrintStatement
        └── expression: Identifier
            └── name: x
```

**Purpose:** Helps users visualize the hierarchical structure of their programs.

#### 7. `gui/symbol_table_viewer.py`

Displays declared variables and their values in a table.

Example:

| Variable | Value |
|---|---:|
| x | 10 |
| y | 20 |
| sum | 30 |

**Purpose:** Visualizes the symbol table generated during semantic analysis.

#### 8. `gui/tac_viewer.py`

Displays the Three-Address Code generated by the compiler.

**Purpose:** Allows users to inspect the intermediate representation before target-code generation.

#### 9. `gui/output_panel.py`

Provides three output tabs:

- Output
- Errors
- Compiler Log

The Output tab displays program results.

The Errors tab displays compilation or execution errors.

The Compiler Log tab displays the progress of the compilation phases.

**Purpose:** Provides a central place for program output, errors and compiler activity.

---

### C. Examples and Testing

#### 1. `examples/arithmetic.mini`

Contains a sample NexLang program demonstrating:

- Variable declarations.
- Arithmetic operations.
- Multiplication and division.
- Parenthesized expressions.
- Print statements.
- Comments.

It is useful for testing the complete compiler.

#### 2. `tests/test_lexer.py`

Tests lexical analysis by generating and displaying tokens and lexical errors.

#### 3. `tests/test_parser.py`

Tests syntax analysis and AST construction.

#### 4. `tests/test_semantic.py`

Tests semantic analysis, including:

- Valid programs.
- Duplicate variable declarations.
- Undeclared variables.
- Division by zero.

#### 5. `tests/test_tac.py`

Tests the generation of Three-Address Code.

#### 6. `tests/test_executor.py`

Tests the complete backend pipeline, including:

- Lexical analysis.
- Syntax analysis.
- Semantic analysis.
- TAC generation.
- Python code generation.
- Program execution.

It also checks expected output.

### D. Root-Level Files

#### `main.py`

The command-line entry point of the compiler.

It accepts a NexLang source file as a command-line argument, reads its contents, and calls the compilation pipeline.

Example:

```powershell
python main.py examples/arithmetic.mini
```

Important: This file currently launches the CLI compiler, not the graphical IDE.

#### `requirements.txt`

Contains the Python dependencies:

```text
customtkinter
graphviz
pytest
```

#### `.gitignore`

Specifies files and folders that should not be tracked by Git, such as:

- Python cache files.
- Virtual environments.
- IDE configuration files.
- Temporary files.
- Generated files.
- Build folders.

#### `LICENSE`

Contains the MIT License for the project.

#### `README.md`

Provides project information, installation instructions, architecture, file descriptions, execution instructions and documentation.

## 6. Complete Compiler Workflow

NexLang follows a multi-phase compiler architecture.

```text
             NexLang Source Code
                     |
                     v
             1. Lexical Analysis
                 (Lexer)
                     |
                     v
                Token Stream
                     |
                     v
             2. Syntax Analysis
                 (Parser)
                     |
                     v
           Abstract Syntax Tree (AST)
                     |
                     v
             3. Semantic Analysis
             (Semantic Analyzer)
                     |
                     v
                 Symbol Table
                     |
                     v
          4. Intermediate Code Generation
                (TAC Generator)
                     |
                     v
             Three-Address Code
                     |
                     v
              5. Code Generation
               (Python Generator)
                     |
                     v
               Generated Python
                     |
                     v
              6. Program Execution
                  (Executor)
                     |
                     v
                Final Output
```

### Phase 1: Lexical Analysis

The user writes source code in the editor.

The lexer reads the source code character by character and generates tokens.

Example:

```text
LET x = 10
```

Token output:

```text
LET
IDENTIFIER(x)
ASSIGN(=)
NUMBER(10)
NEWLINE
```

The lexer also tracks line and column positions and detects invalid characters.

### Phase 2: Syntax Analysis

The parser receives the tokens.

It checks whether the tokens follow the NexLang grammar.

For example, it checks:

- Whether the program starts with `START`.
- Whether statements are correctly written.
- Whether expressions are valid.
- Whether the program ends with `END`.

After successful parsing, the parser creates an AST.

### Phase 3: Semantic Analysis

The semantic analyzer receives the AST.

It checks whether variables are declared before use and whether declarations are valid.

It also evaluates expressions to detect invalid arithmetic operations such as division by zero.

The symbol table stores variable names and values.

### Phase 4: Intermediate Code Generation

The TAC generator receives the AST.

It converts complex expressions into simple instructions using temporary variables.

For example:

```text
LET result = x + y * 2
```

Becomes:

```text
t1 = y * 2
t2 = x + t1
result = t2
```

### Phase 5: Code Generation

The code generator converts TAC into Python code.

Example:

```text
result = t2
PRINT result
```

Becomes:

```python
result = t2
print(result)
```

### Phase 6: Program Execution

The executor runs the generated Python code.

It captures the output and returns it to the GUI.

The GUI displays the result in the Output tab.

## 7. How the GUI and Backend Work Together

The GUI does not implement a separate compiler. It uses the compiler modules from the `compiler/` directory.

When the user clicks the Run button:

1. `toolbar.py` calls the Run callback.
2. `main_window.py` executes `run_compiler()`.
3. `editor.py` provides the source code.
4. `lexer.py` generates tokens.
5. `token_viewer.py` displays the tokens.
6. `parser.py` constructs the AST.
7. `tree_viewer.py` displays the AST.
8. `semantic.py` performs semantic checks.
9. `symbol_table.py` maintains variable information.
10. `symbol_table_viewer.py` displays variables.
11. `tac_generator.py` generates intermediate code.
12. `tac_viewer.py` displays TAC.
13. `code_generator.py` generates Python code.
14. `executor.py` executes the generated code.
15. `output_panel.py` displays the final output, errors and compiler log.

This separation makes the project modular and easier to maintain.

## 8. Installation and Setup

### Requirements

- Python 3.11 or compatible Python version.
- pip.
- Windows, Linux or macOS.
- Git (optional, for cloning the repository).

### Step 1: Clone the Repository

```powershell
git clone https://github.com/Taufiq-Ur-Rahim/Mini-Lang-Compiler.git
```

### Step 2: Open the Project Folder

```powershell
cd Mini-Lang-Compiler
```

### Step 3: Create a Virtual Environment

```powershell
python -m venv venv
```

### Step 4: Activate the Virtual Environment

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```powershell
pip install -r requirements.txt
```

## 9. How to Run the Project

### Option A: Run the Graphical IDE

From the project root:

```powershell
python -m gui.main_window
```

This launches the NexLang graphical interface.

Write or open a `.mini` file and click Run.

### Option B: Run the Command-Line Compiler

```powershell
python main.py examples/arithmetic.mini
```

This executes the compiler through the terminal.

**Note:** `python main.py` without a source-file argument displays the usage message because the CLI expects a file path.

## 10. Testing the Compiler

The project contains scripts for testing individual compiler phases and the complete backend.

Run these commands from the project root:

```powershell
python -m tests.test_lexer
```

```powershell
python -m tests.test_parser
```

```powershell
python -m tests.test_semantic
```

```powershell
python -m tests.test_tac
```

```powershell
python -m tests.test_executor
```

These scripts demonstrate the behavior of the compiler components.

## 11. Error Handling

NexLang supports error detection at different stages.

| Error Category | Example |
|---|---|
| Lexical Error | Invalid character |
| Syntax Error | Missing `END` |
| Semantic Error | Duplicate variable |
| Semantic Error | Undeclared variable |
| Semantic Error | Division by zero |
| Runtime Error | Error during generated-code execution |

Examples:

**Duplicate variable:**

```text
START
LET x = 10
LET x = 20
END
```

**Undeclared variable:**

```text
START
PRINT y
END
```

**Division by zero:**

```text
START
LET x = 10 / 0
END
```

The compiler stops when an error prevents successful completion of the compilation process.

## 12. Current Features and Limitations

### Implemented Features

- Custom NexLang syntax.
- Lexical analysis.
- Token generation with line and column positions.
- Recursive-descent syntax parser.
- AST construction.
- Semantic validation.
- Symbol table.
- Arithmetic expressions.
- Three-Address Code generation.
- Python code generation.
- Program execution.
- Error reporting.
- Graphical code editor.
- Syntax highlighting.
- Token visualization.
- AST visualization.
- Symbol table visualization.
- TAC visualization.
- Output, error and compiler log panels.
- New, Open, Save and Run operations.

### Current Limitations

- The language supports a small set of statements and arithmetic operations.
- Conditional statements and loops are not implemented.
- Functions and arrays are not implemented.
- There is no separate static type system.
- There is no optimization phase.
- The target code is Python, not native machine code.
- Graphviz is listed as a dependency but is not currently integrated into the inspected GUI implementation.
- The executor uses Python `exec()` and should only execute trusted generated code.

## 13. Future Enhancements

Possible improvements include:

- Conditional statements (`IF/ELSE`).
- Loops (`WHILE`).
- Functions and parameters.
- Stronger type checking.
- Better error recovery.
- Code optimization.
- Interactive step-by-step compilation.
- Graphviz-based AST visualization.
- Improved syntax highlighting.
- Autocomplete and code suggestions.
- More educational examples and tutorials.

## 14. Important Viva Questions and Answers

**Q1. What is NexLang?**

NexLang is an educational mini-language compiler with a graphical IDE that demonstrates the main phases of compiler construction.

**Q2. What is a compiler?**

A compiler translates a program written in one programming language into another representation or language.

**Q3. What is lexical analysis?**

Lexical analysis is the first compiler phase. It converts source-code characters into tokens.

**Q4. What is a token?**

A token is a meaningful unit of source code, such as a keyword, identifier, number or operator.

**Q5. What is syntax analysis?**

Syntax analysis checks whether tokens follow the grammar of the programming language.

**Q6. What is an AST?**

An Abstract Syntax Tree is a hierarchical representation of the logical structure of a program.

**Q7. What is semantic analysis?**

Semantic analysis checks the meaning of a program, including variable declarations and valid operations.

**Q8. What is a symbol table?**

A symbol table stores information about identifiers, such as variable names and their values.

**Q9. What is Three-Address Code?**

TAC is an intermediate representation in which complex expressions are divided into simple instructions, generally using temporary variables.

**Q10. Why do we generate intermediate code?**

Intermediate code separates the front end of a compiler from target-code generation and makes later processing easier.

**Q11. What is code generation in NexLang?**

The code generator converts TAC instructions into Python code.

**Q12. How is the generated program executed?**

The Executor uses Python's `exec()` function and captures the output through a custom print function.

**Q13. Which parsing technique is used?**

The project uses recursive-descent parsing, a top-down parsing technique.

**Q14. How does the compiler handle operator precedence?**

The parser uses separate methods for addition, multiplication and unary expressions. This ensures multiplication and division are handled before addition and subtraction.

**Q15. What is the difference between lexical and syntax errors?**

A lexical error occurs when the lexer encounters an invalid character or token. A syntax error occurs when tokens do not follow the language grammar.

**Q16. Why is Python used as the target language?**

Python provides a simple target representation for demonstrating code generation and program execution without implementing a machine-code backend.

**Q17. What is the role of CustomTkinter?**

CustomTkinter provides the modern graphical interface, including buttons, frames, tabs and text widgets.

**Q18. What happens when the Run button is clicked?**

The GUI retrieves the source code and passes it through lexical analysis, syntax analysis, semantic analysis, TAC generation, Python code generation and execution.

**Q19. Does NexLang generate machine code?**

No. The current implementation generates Python code from TAC and executes it using Python.

**Q20. Why is the project modular?**

Each compiler phase is implemented in a separate file. This improves readability, testing, maintenance and future development.

## 15. Conclusion

NexLang demonstrates how a programming language compiler works internally, from reading source code to executing a program.

It combines a modular Python compiler backend with a graphical IDE that makes the compilation process easier to understand.

The project is designed for educational purposes, particularly for students learning compiler construction, lexical analysis, parsing, semantic analysis, intermediate code generation and target-code generation.

---

**Project Name:** NexLang: Interactive Mini Compiler and Code Visualization System

**Repository:** https://github.com/Taufiq-Ur-Rahim/Mini-Lang-Compiler

**License:** MIT