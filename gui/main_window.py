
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


# ---------------- THEME CONFIGURATION ----------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class NexLangIDE(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("NexLang - Mini Language Compiler IDE")
        self.geometry("1450x900")
        self.minsize(1100, 700)

        self.current_file = None

        self.configure(fg_color="#1e222a")

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.create_toolbar()
        self.create_workspace()

    # ==================================================
    # TOOLBAR
    # ==================================================

    def create_toolbar(self):

        self.toolbar = ToolBar(
            self,
            new_callback=self.new_file,
            open_callback=self.open_file,
            save_callback=self.save_file,
            run_callback=self.run_compiler,
            fg_color="#20232b",
            corner_radius=8
        )

        self.toolbar.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=12,
            pady=(12, 8)
        )

    # ==================================================
    # MAIN WORKSPACE
    # ==================================================

    def create_workspace(self):

        self.workspace = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.workspace.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=12,
            pady=5
        )

        self.workspace.grid_columnconfigure(0, weight=7)
        self.workspace.grid_columnconfigure(1, weight=4)
        self.workspace.grid_rowconfigure(0, weight=1)

        # ---------------- EDITOR PANEL ----------------

        self.left_panel = ctk.CTkFrame(
            self.workspace,
            fg_color="#282c34",
            corner_radius=8
        )

        self.left_panel.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 6)
        )

        self.left_panel.grid_rowconfigure(1, weight=1)
        self.left_panel.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            self.left_panel,
            text="CODE EDITOR",
            font=("Arial", 15, "bold"),
            text_color="#61afef"
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=15,
            pady=12
        )

        self.editor = CodeEditor(self.left_panel)

        self.editor.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=8,
            pady=(0, 8)
        )

        # ---------------- RIGHT PANEL ----------------

        self.right_panel = ctk.CTkFrame(
            self.workspace,
            fg_color="#282c34",
            corner_radius=8
        )

        self.right_panel.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=(6, 0)
        )

        self.right_panel.grid_rowconfigure(0, weight=1)
        self.right_panel.grid_columnconfigure(0, weight=1)

        self.viewer_tabs = ctk.CTkTabview(
            self.right_panel,
            corner_radius=8,
            segmented_button_selected_color="#2878b5",
            segmented_button_selected_hover_color="#1e6095"
        )

        self.viewer_tabs.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=7,
            pady=7
        )

        self.viewer_tabs.add("Tokens")
        self.viewer_tabs.add("Syntax Tree")
        self.viewer_tabs.add("Symbols")
        self.viewer_tabs.add("TAC")

        # TOKEN VIEWER

        self.token_viewer = TokenViewer(
            self.viewer_tabs.tab("Tokens")
        )

        self.token_viewer.pack(
            fill="both",
            expand=True,
            padx=4,
            pady=4
        )

        # SYNTAX TREE VIEWER

        self.tree_viewer = TreeViewer(
            self.viewer_tabs.tab("Syntax Tree")
        )

        self.tree_viewer.pack(
            fill="both",
            expand=True,
            padx=4,
            pady=4
        )

        # SYMBOL TABLE VIEWER

        self.symbol_viewer = SymbolTableViewer(
            self.viewer_tabs.tab("Symbols")
        )

        self.symbol_viewer.pack(
            fill="both",
            expand=True,
            padx=4,
            pady=4
        )

        # THREE ADDRESS CODE VIEWER

        self.tac_viewer = TACViewer(
            self.viewer_tabs.tab("TAC")
        )

        self.tac_viewer.pack(
            fill="both",
            expand=True,
            padx=4,
            pady=4
        )

        # ---------------- BOTTOM OUTPUT PANEL ----------------

        self.bottom_panel = ctk.CTkFrame(
            self,
            height=220,
            fg_color="#282c34",
            corner_radius=8
        )

        self.bottom_panel.grid(
            row=2,
            column=0,
            sticky="ew",
            padx=12,
            pady=(5, 12)
        )

        self.bottom_panel.grid_propagate(False)

        self.bottom_panel.grid_rowconfigure(1, weight=1)
        self.bottom_panel.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            self.bottom_panel,
            text="PROGRAM OUTPUT",
            font=("Arial", 15, "bold"),
            text_color="#61afef"
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=15,
            pady=8
        )

        self.output_panel = OutputPanel(self.bottom_panel)

        self.output_panel.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=8,
            pady=(0, 8)
        )

    # ==================================================
    # FILE OPERATIONS
    # ==================================================

    def new_file(self):

        self.editor.set_code("")
        self.current_file = None

        self.output_panel.clear()

        self.tree_viewer.update_tree(None)
        self.symbol_viewer.update_symbols({})
        self.tac_viewer.update_tac([])

        self.viewer_tabs.set("Tokens")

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

            content = Path(path).read_text(
                encoding="utf-8"
            )

            self.editor.set_code(content)

            self.current_file = path

            self.output_panel.show_logs(
                f"Opened file successfully:\n{path}"
            )

        except Exception as error:

            self.output_panel.show_errors(
                f"FILE ERROR:\n{error}"
            )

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
                f"File saved successfully:\n{path}"
            )

        except Exception as error:

            self.output_panel.show_errors(
                f"SAVE ERROR:\n{error}"
            )

    # ==================================================
    # COMPILER EXECUTION
    # ==================================================

    def run_compiler(self):

        source_code = self.editor.get_code()

        self.output_panel.clear()

        logs = []

        try:

            # LEXICAL ANALYSIS

            logs.append("[1] Lexical Analysis")

            lexer = Lexer(source_code)

            tokens = lexer.tokenize()

            self.token_viewer.update_tokens(tokens)

            lexer_errors = lexer.get_errors()

            if lexer_errors:
                raise Exception(
                    "\n".join(map(str, lexer_errors))
                )

            logs.append("Lexical Analysis Successful!")

            # SYNTAX ANALYSIS

            logs.append("\n[2] Syntax Analysis")

            parser = Parser(tokens)

            ast = parser.parse()

            self.tree_viewer.update_tree(ast)

            logs.append("Syntax Analysis Successful!")

            # SEMANTIC ANALYSIS

            logs.append("\n[3] Semantic Analysis")

            analyzer = SemanticAnalyzer()

            symbol_table = analyzer.analyze(ast)

            if symbol_table is None:

                symbol_table = getattr(
                    analyzer,
                    "symbol_table",
                    {}
                )

            self.symbol_viewer.update_symbols(
                symbol_table
            )

            logs.append("Semantic Analysis Successful!")

            # THREE ADDRESS CODE

            logs.append(
                "\n[4] Intermediate Code Generation"
            )

            tac_generator = TACGenerator()

            instructions = tac_generator.generate(ast)

            self.tac_viewer.update_tac(instructions)

            logs.append(
                "Three Address Code Generated!"
            )

            # CODE GENERATION

            logs.append("\n[5] Code Generation")

            code_generator = CodeGenerator()

            generated_code = code_generator.generate(
                instructions
            )

            logs.append("Code Generation Successful!")

            # PROGRAM EXECUTION

            logs.append("\n[6] Program Execution")

            executor = Executor()

            result = executor.execute(generated_code)

            if result is None:

                output = ""

            elif isinstance(result, (list, tuple)):

                output = "\n".join(
                    map(str, result)
                )

            else:

                output = str(result)

            self.output_panel.show_output(
                output if output else
                "Program executed successfully."
            )

            self.output_panel.show_errors(
                "No errors found."
            )

            logs.append(
                "Program Executed Successfully!"
            )

            # OPEN ACTUAL SYNTAX TREE AFTER SUCCESS

            self.viewer_tabs.set("Syntax Tree")

        except Exception as error:

            self.output_panel.show_errors(
                f"COMPILATION ERROR:\n\n{error}"
            )

            logs.append(
                "\nCompilation stopped due to an error."
            )

        finally:

            self.output_panel.show_logs(
                "\n".join(logs)
            )


# ======================================================
# APPLICATION ENTRY POINT
# ======================================================

if __name__ == "__main__":

    app = NexLangIDE()

    app.mainloop()
