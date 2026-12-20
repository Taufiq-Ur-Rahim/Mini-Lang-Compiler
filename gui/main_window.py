
import customtkinter as ctk
from tkinter import filedialog, ttk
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


# ---------------- THEME ----------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

BG = "#111827"
PANEL = "#1B2535"
PANEL_ALT = "#202D40"
BORDER = "#2D3B50"
TEXT = "#E5EAF3"
MUTED = "#94A3B8"
ACCENT = "#38BDF8"
GREEN = "#22C55E"
RED = "#F87171"


class NexLangIDE(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("NexLang | Interactive Mini Compiler")
        self.geometry("1500x920")
        self.minsize(1100, 720)
        self.configure(fg_color=BG)

        self.current_file = None

        self.configure_table_style()

        # Main window layout
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=7)
        self.grid_rowconfigure(3, weight=3)

        self.create_header()
        self.create_toolbar()
        self.create_workspace()
        self.create_console()
        self.create_status_bar()

    # ---------------- TABLE STYLE ----------------

    def configure_table_style(self):

        style = ttk.Style(self)
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="#172334",
            foreground="#DCE6F2",
            fieldbackground="#172334",
            rowheight=32,
            font=("Consolas", 11),
            borderwidth=0
        )

        style.configure(
            "Treeview.Heading",
            background="#26374D",
            foreground=ACCENT,
            font=("Arial", 10, "bold"),
            relief="flat",
            padding=8
        )

        style.map(
            "Treeview",
            background=[("selected", "#075985")],
            foreground=[("selected", "#FFFFFF")]
        )

    # ---------------- HEADER ----------------

    def create_header(self):

        header = ctk.CTkFrame(
            self,
            fg_color=BG,
            corner_radius=0,
            height=65
        )
        header.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=20,
            pady=(12, 2)
        )

        header.grid_columnconfigure(1, weight=1)

        logo = ctk.CTkFrame(
            header,
            fg_color="transparent"
        )
        logo.grid(row=0, column=0, sticky="w")

        ctk.CTkLabel(
            logo,
            text="N",
            width=42,
            height=42,
            corner_radius=12,
            fg_color="#075985",
            text_color="white",
            font=("Arial", 23, "bold")
        ).pack(side="left", padx=(0, 12))

        title_area = ctk.CTkFrame(
            logo,
            fg_color="transparent"
        )
        title_area.pack(side="left")

        ctk.CTkLabel(
            title_area,
            text="NexLang IDE",
            font=("Arial", 21, "bold"),
            text_color=TEXT
        ).pack(anchor="w")

        ctk.CTkLabel(
            title_area,
            text="INTERACTIVE MINI COMPILER",
            font=("Arial", 9, "bold"),
            text_color=MUTED
        ).pack(anchor="w")

        ctk.CTkLabel(
            header,
            text="Compiler Construction Project",
            font=("Arial", 11),
            text_color=MUTED
        ).grid(
            row=0,
            column=2,
            sticky="e",
            padx=10
        )

    # ---------------- TOOLBAR ----------------

    def create_toolbar(self):

        self.toolbar = ToolBar(
            self,
            new_callback=self.new_file,
            open_callback=self.open_file,
            save_callback=self.save_file,
            run_callback=self.run_compiler,
            fg_color=PANEL,
            corner_radius=12
        )

        self.toolbar.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=20,
            pady=(8, 12)
        )

    # ---------------- WORKSPACE ----------------

    def create_workspace(self):

        workspace = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        workspace.grid(
            row=2,
            column=0,
            sticky="nsew",
            padx=20,
            pady=(0, 10)
        )

        workspace.grid_columnconfigure(0, weight=6)
        workspace.grid_columnconfigure(1, weight=4)
        workspace.grid_rowconfigure(0, weight=1)

        # EDITOR PANEL

        editor_panel = ctk.CTkFrame(
            workspace,
            fg_color=PANEL,
            corner_radius=12,
            border_width=1,
            border_color=BORDER
        )

        editor_panel.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 7)
        )

        editor_panel.grid_columnconfigure(0, weight=1)
        editor_panel.grid_rowconfigure(1, weight=1)

        editor_header = ctk.CTkFrame(
            editor_panel,
            fg_color="transparent",
            height=48
        )

        editor_header.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=16,
            pady=(8, 2)
        )

        ctk.CTkLabel(
            editor_header,
            text="</>  SOURCE CODE",
            font=("Arial", 12, "bold"),
            text_color=ACCENT
        ).pack(side="left", pady=8)

        ctk.CTkLabel(
            editor_header,
            text=".mini",
            fg_color=PANEL_ALT,
            corner_radius=6,
            text_color=MUTED,
            font=("Consolas", 10),
            padx=10,
            pady=5
        ).pack(side="right", pady=6)

        self.editor = CodeEditor(editor_panel)

        self.editor.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=10,
            pady=(0, 10)
        )

        # COMPILER INSPECTOR PANEL

        viewer_panel = ctk.CTkFrame(
            workspace,
            fg_color=PANEL,
            corner_radius=12,
            border_width=1,
            border_color=BORDER
        )

        viewer_panel.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=(7, 0)
        )

        viewer_panel.grid_columnconfigure(0, weight=1)
        viewer_panel.grid_rowconfigure(1, weight=1)

        ctk.CTkLabel(
            viewer_panel,
            text="COMPILER INSPECTOR",
            font=("Arial", 12, "bold"),
            text_color=ACCENT
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=17,
            pady=(15, 5)
        )

        self.viewer_tabs = ctk.CTkTabview(
            viewer_panel,
            corner_radius=10,
            fg_color=PANEL,
            segmented_button_fg_color=PANEL_ALT,
            segmented_button_selected_color="#0369A1",
            segmented_button_selected_hover_color="#0284C7",
            segmented_button_unselected_color=PANEL_ALT,
            segmented_button_unselected_hover_color=BORDER,
            text_color=TEXT
        )

        self.viewer_tabs.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=10,
            pady=(4, 10)
        )

        self.viewer_tabs.add("Tokens")
        self.viewer_tabs.add("Syntax Tree")
        self.viewer_tabs.add("Symbols")
        self.viewer_tabs.add("TAC")

        self.token_viewer = TokenViewer(
            self.viewer_tabs.tab("Tokens")
        )
        self.token_viewer.pack(
            fill="both",
            expand=True,
            padx=5,
            pady=5
        )

        self.tree_viewer = TreeViewer(
            self.viewer_tabs.tab("Syntax Tree")
        )
        self.tree_viewer.pack(
            fill="both",
            expand=True,
            padx=5,
            pady=5
        )

        self.symbol_viewer = SymbolTableViewer(
            self.viewer_tabs.tab("Symbols")
        )
        self.symbol_viewer.pack(
            fill="both",
            expand=True,
            padx=5,
            pady=5
        )

        self.tac_viewer = TACViewer(
            self.viewer_tabs.tab("TAC")
        )
        self.tac_viewer.pack(
            fill="both",
            expand=True,
            padx=5,
            pady=5
        )

    # ---------------- OUTPUT CONSOLE ----------------

    def create_console(self):

        console_panel = ctk.CTkFrame(
            self,
            fg_color=PANEL,
            corner_radius=12,
            border_width=1,
            border_color=BORDER
        )

        console_panel.grid(
            row=3,
            column=0,
            sticky="nsew",
            padx=20,
            pady=(0, 8)
        )

        console_panel.grid_columnconfigure(0, weight=1)
        console_panel.grid_rowconfigure(1, weight=1)

        ctk.CTkLabel(
            console_panel,
            text="TERMINAL  /  PROGRAM OUTPUT",
            font=("Arial", 11, "bold"),
            text_color=ACCENT
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=16,
            pady=(9, 2)
        )

        self.output_panel = OutputPanel(console_panel)

        self.output_panel.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=10,
            pady=(2, 9)
        )

    # ---------------- STATUS BAR ----------------

    def create_status_bar(self):

        status = ctk.CTkFrame(
            self,
            fg_color=BG,
            corner_radius=0,
            height=30
        )

        status.grid(
            row=4,
            column=0,
            sticky="ew",
            padx=22,
            pady=(0, 5)
        )

        self.status_label = ctk.CTkLabel(
            status,
            text="●  Ready",
            text_color=GREEN,
            font=("Arial", 10, "bold")
        )
        self.status_label.pack(side="left")

        ctk.CTkLabel(
            status,
            text="NexLang  |  Python Compiler Backend",
            text_color=MUTED,
            font=("Arial", 10)
        ).pack(side="right")

    # ---------------- FILE OPERATIONS ----------------

    def new_file(self):

        self.editor.set_code("")
        self.current_file = None
        self.output_panel.clear()

        self.token_viewer.update_tokens([])
        self.tree_viewer.update_tree(None)
        self.symbol_viewer.update_symbols({})
        self.tac_viewer.update_tac([])

        self.viewer_tabs.set("Tokens")

        self.status_label.configure(
            text="●  New file",
            text_color=ACCENT
        )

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
                f"Opened file successfully:\n{path}"
            )

            self.status_label.configure(
                text="●  File opened",
                text_color=GREEN
            )

        except Exception as error:
            self.output_panel.show_errors(
                f"FILE ERROR:\n{error}"
            )

            self.status_label.configure(
                text="●  File error",
                text_color=RED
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

            self.status_label.configure(
                text="●  File saved",
                text_color=GREEN
            )

        except Exception as error:
            self.output_panel.show_errors(
                f"SAVE ERROR:\n{error}"
            )

            self.status_label.configure(
                text="●  Save error",
                text_color=RED
            )

    # ---------------- COMPILER PIPELINE ----------------

    def run_compiler(self):

        source_code = self.editor.get_code()
        self.output_panel.clear()

        logs = []

        self.status_label.configure(
            text="●  Compiling...",
            text_color=ACCENT
        )

        try:

            # 1. LEXICAL ANALYSIS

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

            # 2. SYNTAX ANALYSIS

            logs.append("\n[2] Syntax Analysis")

            parser = Parser(tokens)
            ast = parser.parse()

            self.tree_viewer.update_tree(ast)

            logs.append("Syntax Analysis Successful!")

            # 3. SEMANTIC ANALYSIS

            logs.append("\n[3] Semantic Analysis")

            analyzer = SemanticAnalyzer()
            symbol_table = analyzer.analyze(ast)

            if symbol_table is None:
                symbol_table = getattr(
                    analyzer,
                    "symbol_table",
                    {}
                )

            self.symbol_viewer.update_symbols(symbol_table)

            logs.append("Semantic Analysis Successful!")

            # 4. INTERMEDIATE CODE GENERATION

            logs.append("\n[4] Intermediate Code Generation")

            tac_generator = TACGenerator()
            instructions = tac_generator.generate(ast)

            self.tac_viewer.update_tac(instructions)

            logs.append("Three Address Code Generated!")

            # 5. CODE GENERATION

            logs.append("\n[5] Code Generation")

            code_generator = CodeGenerator()
            generated_code = code_generator.generate(instructions)

            logs.append("Code Generation Successful!")

            # 6. PROGRAM EXECUTION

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
                output if output else
                "Program executed successfully."
            )

            self.output_panel.show_errors("No errors found.")

            logs.append("Program Executed Successfully!")

            self.viewer_tabs.set("Syntax Tree")

            self.status_label.configure(
                text="●  Compilation successful",
                text_color=GREEN
            )

        except Exception as error:

            self.output_panel.show_errors(
                f"COMPILATION ERROR:\n\n{error}"
            )

            logs.append(
                "\nCompilation stopped due to an error."
            )

            self.status_label.configure(
                text="●  Compilation failed",
                text_color=RED
            )

        finally:
            self.output_panel.show_logs("\n".join(logs))


# ---------------- APPLICATION ENTRY POINT ----------------

if __name__ == "__main__":

    app = NexLangIDE()
    app.mainloop()
