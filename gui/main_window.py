
import customtkinter as ctk
from tkinter import filedialog
from pathlib import Path

from gui.editor import CodeEditor
from gui.toolbar import ToolBar
from gui.output_panel import OutputPanel
from gui.token_viewer import TokenViewer
from gui.tree_viewer import TreeViewer
from gui.symbol_table_viewer import SymbolTableViewer
from gui.tac_viewer import TACViewer

from compiler.lexer import Lexer
from compiler.parser import Parser
from compiler.semantic import SemanticAnalyzer
from compiler.tac_generator import TACGenerator
from compiler.code_generator import CodeGenerator
from compiler.executor import Executor


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class NexLangIDE(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("NexLang - Mini Language Compiler IDE")
        self.geometry("1400x850")
        self.minsize(1000, 650)

        self.current_file = None

        self.configure(fg_color="#1e222a")

        self.create_toolbar()
        self.create_workspace()

    def create_toolbar(self):

        self.toolbar = ToolBar(
            self,
            new_callback=self.new_file,
            open_callback=self.open_file,
            save_callback=self.save_file,
            run_callback=self.run_compiler,
            fg_color="#20232b"
        )

        self.toolbar.pack(fill="x", padx=8, pady=8)

    def create_workspace(self):

        self.workspace = ctk.CTkFrame(
            self,
            fg_color="#1e222a"
        )

        self.workspace.pack(
            fill="both",
            expand=True,
            padx=8,
            pady=(0, 8)
        )

        # Main editor area

        self.left_panel = ctk.CTkFrame(
            self.workspace,
            fg_color="#282c34"
        )

        self.left_panel.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 5)
        )

        ctk.CTkLabel(
            self.left_panel,
            text="Code Editor",
            font=("Arial", 15, "bold")
        ).pack(anchor="w", padx=12, pady=8)

        self.editor = CodeEditor(self.left_panel)
        self.editor.pack(fill="both", expand=True, padx=5, pady=5)

        # Right-side compiler viewers

        self.right_panel = ctk.CTkFrame(
            self.workspace,
            width=380,
            fg_color="#282c34"
        )

        self.right_panel.pack(
            side="right",
            fill="both",
            padx=(5, 0)
        )

        self.right_panel.pack_propagate(False)

        self.viewer_tabs = ctk.CTkTabview(self.right_panel)
        self.viewer_tabs.pack(
            fill="both",
            expand=True,
            padx=5,
            pady=5
        )

        self.viewer_tabs.add("Tokens")
        self.viewer_tabs.add("Syntax Tree")
        self.viewer_tabs.add("Symbols")
        self.viewer_tabs.add("TAC")

        self.token_viewer = TokenViewer(
            self.viewer_tabs.tab("Tokens")
        )
        self.token_viewer.pack(fill="both", expand=True)

        self.tree_viewer = TreeViewer(
            self.viewer_tabs.tab("Syntax Tree")
        )
        self.tree_viewer.pack(fill="both", expand=True)

        self.symbol_viewer = SymbolTableViewer(
            self.viewer_tabs.tab("Symbols")
        )
        self.symbol_viewer.pack(fill="both", expand=True)

        self.tac_viewer = TACViewer(
            self.viewer_tabs.tab("TAC")
        )
        self.tac_viewer.pack(fill="both", expand=True)

        # Bottom output area

        self.bottom_panel = ctk.CTkFrame(
            self,
            height=210,
            fg_color="#282c34"
        )

        self.bottom_panel.pack(
            fill="both",
            padx=8,
            pady=(0, 8)
        )

        ctk.CTkLabel(
            self.bottom_panel,
            text="Program Output",
            font=("Arial", 15, "bold")
        ).pack(anchor="w", padx=12, pady=5)

        self.output_panel = OutputPanel(self.bottom_panel)

        self.output_panel.pack(
            fill="both",
            expand=True,
            padx=5,
            pady=5
        )

    # ---------------- FILE OPERATIONS ----------------

    def new_file(self):

        self.editor.set_code("")
        self.current_file = None
        self.output_panel.clear()

    def open_file(self):

        path = filedialog.askopenfilename(
            filetypes=[
                ("NexLang Files", "*.mini"),
                ("Text Files", "*.txt"),
                ("All Files", "*.*")
            ]
        )

        if not path:
            return

        try:
            content = Path(path).read_text(encoding="utf-8")

            self.editor.set_code(content)
            self.current_file = path

            self.output_panel.show_logs(
                f"Opened file: {path}"
            )

        except Exception as error:
            self.output_panel.show_errors(str(error))

    def save_file(self):

        path = self.current_file

        if not path:
            path = filedialog.asksaveasfilename(
                defaultextension=".mini",
                filetypes=[
                    ("NexLang Files", "*.mini"),
                    ("All Files", "*.*")
                ]
            )

        if not path:
            return

        try:
            Path(path).write_text(
                self.editor.get_code(),
                encoding="utf-8"
            )

            self.current_file = path

            self.output_panel.show_logs(
                f"File saved successfully: {path}"
            )

        except Exception as error:
            self.output_panel.show_errors(str(error))

    # ---------------- COMPILER ----------------

    def run_compiler(self):

        source_code = self.editor.get_code()

        self.output_panel.clear()

        logs = []

        try:

            logs.append("[1] Lexical Analysis")

            lexer = Lexer(source_code)
            tokens = lexer.tokenize()

            self.token_viewer.update_tokens(tokens)

            lexer_errors = lexer.get_errors()

            if lexer_errors:
                raise Exception("\n".join(map(str, lexer_errors)))

            logs.append("Lexical Analysis Successful!")

            # Parser

            logs.append("\n[2] Syntax Analysis")

            parser = Parser(tokens)
            ast = parser.parse()

            self.tree_viewer.update_tree(ast)

            logs.append("Syntax Analysis Successful!")

            # Semantic Analysis

            logs.append("\n[3] Semantic Analysis")

            analyzer = SemanticAnalyzer()
            symbol_table = analyzer.analyze(ast)

            if symbol_table is None:
                symbol_table = getattr(
                    analyzer, "symbol_table", {}
                )

            self.symbol_viewer.update_symbols(symbol_table)

            logs.append("Semantic Analysis Successful!")

            # Three Address Code

            logs.append("\n[4] Intermediate Code Generation")

            tac_generator = TACGenerator()
            instructions = tac_generator.generate(ast)

            self.tac_viewer.update_tac(instructions)

            logs.append("Three Address Code Generated!")

            # Code Generation

            logs.append("\n[5] Code Generation")

            code_generator = CodeGenerator()
            generated_code = code_generator.generate(instructions)

            logs.append("Code Generation Successful!")

            # Execution

            logs.append("\n[6] Program Execution")

            executor = Executor()
            result = executor.execute(generated_code)

            if result is None:
                output = ""
            elif isinstance(result, (list, tuple)):
                output = "\n".join(map(str, result))
            else:
                output = str(result)

            self.output_panel.show_output(
                output if output else "Program executed successfully."
            )

            logs.append("Program Executed Successfully!")

            self.output_panel.show_errors("No errors found.")

            self.viewer_tabs.set("Tokens")

        except Exception as error:

            self.output_panel.show_errors(
                f"COMPILATION ERROR:\n\n{error}"
            )

            logs.append("\nCompilation stopped due to an error.")

        finally:

            self.output_panel.show_logs(
                "\n".join(logs)
            )


if __name__ == "__main__":

    app = NexLangIDE()
    app.mainloop()
