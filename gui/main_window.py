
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
from compiler.executor import ProgramExecutor


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# Theme colors
BG = "#0B1220"
PANEL = "#151F2E"
PANEL_ALT = "#1C2A3D"
BORDER = "#293B52"
TEXT = "#E6EDF7"
MUTED = "#91A3B9"
ACCENT = "#45C7F4"
GREEN = "#27C477"
RED = "#F87171"


class NexLangIDE(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("NexLang | Interactive Mini Compiler")
        self.geometry("1540x940")
        self.minsize(1120, 740)

        self.configure(fg_color=BG)

        self.current_file = None

        self.configure_table_style()

        # Main window layout
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=7)
        self.grid_rowconfigure(3, weight=3)

        # Create interface
        self.create_header()
        self.create_toolbar()
        self.create_workspace()
        self.create_console()
        self.create_status_bar()

        self.bind_shortcuts()

    # ==========================================
    # TABLE STYLE
    # ==========================================

    def configure_table_style(self):

        style = ttk.Style(self)
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="#111B2A",
            foreground="#DCE7F5",
            fieldbackground="#111B2A",
            rowheight=30,
            font=("Cascadia Code", 10),
            borderwidth=0,
        )

        style.configure(
            "Treeview.Heading",
            background="#22334A",
            foreground=ACCENT,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padding=(9, 8),
        )

        style.map(
            "Treeview",
            background=[("selected", "#075985")],
            foreground=[("selected", "#FFFFFF")],
        )

    # ==========================================
    # KEYBOARD SHORTCUTS
    # ==========================================

    def bind_shortcuts(self):

        self.bind("<Control-n>", lambda _e: self.new_file())
        self.bind("<Control-o>", lambda _e: self.open_file())
        self.bind("<Control-s>", lambda _e: self.save_file())
        self.bind("<F5>", lambda _e: self.run_compiler())

    # ==========================================
    # HEADER
    # ==========================================

    def create_header(self):

        header = ctk.CTkFrame(
            self,
            fg_color="transparent",
            corner_radius=0
        )

        header.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=22,
            pady=(14, 7)
        )

        header.grid_columnconfigure(1, weight=1)

        brand = ctk.CTkFrame(
            header,
            fg_color="transparent"
        )

        brand.grid(
            row=0,
            column=0,
            sticky="w"
        )

        ctk.CTkLabel(
            brand,
            text="N",
            width=44,
            height=44,
            corner_radius=13,
            fg_color="#087CA8",
            text_color="#FFFFFF",
            font=("Segoe UI", 24, "bold")
        ).pack(side="left", padx=(0, 12))

        title_box = ctk.CTkFrame(
            brand,
            fg_color="transparent"
        )

        title_box.pack(side="left")

        ctk.CTkLabel(
            title_box,
            text="NexLang IDE",
            font=("Segoe UI", 22, "bold"),
            text_color=TEXT
        ).pack(anchor="w")

        ctk.CTkLabel(
            title_box,
            text="INTERACTIVE MINI COMPILER",
            font=("Segoe UI", 9, "bold"),
            text_color=MUTED
        ).pack(anchor="w", pady=(1, 0))

        ctk.CTkLabel(
            header,
            text="COMPILER CONSTRUCTION  /  PROJECT WORKSPACE",
            font=("Segoe UI", 10, "bold"),
            text_color="#71869F"
        ).grid(
            row=0,
            column=2,
            sticky="e",
            padx=4
        )

    # ==========================================
    # TOOLBAR
    # ==========================================

    def create_toolbar(self):

        self.toolbar = ToolBar(
            self,
            new_callback=self.new_file,
            open_callback=self.open_file,
            save_callback=self.save_file,
            run_callback=self.run_compiler,
        )

        self.toolbar.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=22,
            pady=(5, 13)
        )

    # ==========================================
    # MAIN WORKSPACE
    # ==========================================

    def create_workspace(self):

        workspace = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        workspace.grid(
            row=2,
            column=0,
            sticky="nsew",
            padx=22,
            pady=(0, 12)
        )

        # Resizable divider
        self.splitter = ttk.Panedwindow(
            workspace,
            orient="horizontal"
        )

        self.splitter.pack(
            fill="both",
            expand=True
        )

        # --------------------------------------
        # EDITOR PANEL
        # --------------------------------------

        editor_panel = ctk.CTkFrame(
            self.splitter,
            fg_color=PANEL,
            corner_radius=13,
            border_width=1,
            border_color=BORDER
        )

        editor_panel.grid_columnconfigure(0, weight=1)
        editor_panel.grid_rowconfigure(1, weight=1)

        editor_header = ctk.CTkFrame(
            editor_panel,
            fg_color="transparent"
        )

        editor_header.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=16,
            pady=(11, 7)
        )

        ctk.CTkLabel(
            editor_header,
            text="〈/〉  SOURCE CODE",
            font=("Segoe UI", 11, "bold"),
            text_color=ACCENT
        ).pack(side="left")

        ctk.CTkLabel(
            editor_header,
            text="main.mini",
            fg_color=PANEL_ALT,
            corner_radius=6,
            text_color="#AFC0D4",
            font=("Cascadia Code", 10),
            padx=10,
            pady=5
        ).pack(side="right")

        self.editor = CodeEditor(editor_panel)

        self.editor.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=10,
            pady=(0, 10)
        )

        # --------------------------------------
        # COMPILER INSPECTOR PANEL
        # --------------------------------------

        viewer_panel = ctk.CTkFrame(
            self.splitter,
            fg_color=PANEL,
            corner_radius=13,
            border_width=1,
            border_color=BORDER
        )

        viewer_panel.grid_columnconfigure(0, weight=1)
        viewer_panel.grid_rowconfigure(1, weight=1)

        ctk.CTkLabel(
            viewer_panel,
            text="COMPILER INSPECTOR",
            font=("Segoe UI", 11, "bold"),
            text_color=ACCENT
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=17,
            pady=(15, 5)
        )

        # Inspector tabs
        self.viewer_tabs = ctk.CTkTabview(
            viewer_panel,
            corner_radius=10,
            fg_color=PANEL,
            segmented_button_fg_color=PANEL_ALT,
            segmented_button_selected_color="#087CA8",
            segmented_button_selected_hover_color="#0A91C2",
            segmented_button_unselected_color=PANEL_ALT,
            segmented_button_unselected_hover_color="#2B405A",
            text_color=TEXT,
        )

        self.viewer_tabs.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=10,
            pady=(4, 10)
        )

        for tab_name in (
            "Tokens",
            "Syntax Tree",
            "Symbols",
            "TAC"
        ):
            self.viewer_tabs.add(tab_name)

        # Token viewer
        self.token_viewer = TokenViewer(
            self.viewer_tabs.tab("Tokens")
        )

        self.token_viewer.pack(
            fill="both",
            expand=True,
            padx=5,
            pady=5
        )

        # Syntax tree viewer
        self.tree_viewer = TreeViewer(
            self.viewer_tabs.tab("Syntax Tree")
        )

        self.tree_viewer.pack(
            fill="both",
            expand=True,
            padx=5,
            pady=5
        )

        # Symbol table viewer
        self.symbol_viewer = SymbolTableViewer(
            self.viewer_tabs.tab("Symbols")
        )

        self.symbol_viewer.pack(
            fill="both",
            expand=True,
            padx=5,
            pady=5
        )

        # TAC viewer
        self.tac_viewer = TACViewer(
            self.viewer_tabs.tab("TAC")
        )

        self.tac_viewer.pack(
            fill="both",
            expand=True,
            padx=5,
            pady=5
        )

        # Add panels to resizable splitter
        self.splitter.add(
            editor_panel,
            weight=6
        )

        self.splitter.add(
            viewer_panel,
            weight=5
        )

        # Initial divider position
        self.after(
            400,
            self.set_initial_splitter_position
        )

    def set_initial_splitter_position(self):

        width = self.splitter.winfo_width()

        if width > 100:
            self.splitter.sashpos(
                0,
                int(width * 0.52)
            )

    # ==========================================
    # CONSOLE / OUTPUT
    # ==========================================

    def create_console(self):

        console_panel = ctk.CTkFrame(
            self,
            fg_color=PANEL,
            corner_radius=13,
            border_width=1,
            border_color=BORDER
        )

        console_panel.grid(
            row=3,
            column=0,
            sticky="nsew",
            padx=22,
            pady=(0, 8)
        )

        console_panel.grid_columnconfigure(0, weight=1)
        console_panel.grid_rowconfigure(1, weight=1)

        ctk.CTkLabel(
            console_panel,
            text="TERMINAL  /  PROGRAM OUTPUT",
            font=("Segoe UI", 10, "bold"),
            text_color=ACCENT
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=16,
            pady=(10, 4)
        )

        self.output_panel = OutputPanel(console_panel)

        self.output_panel.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=10,
            pady=(2, 10)
        )

    # ==========================================
    # STATUS BAR
    # ==========================================

    def create_status_bar(self):

        status = ctk.CTkFrame(
            self,
            fg_color="transparent",
            height=25
        )

        status.grid(
            row=4,
            column=0,
            sticky="ew",
            padx=24,
            pady=(0, 6)
        )

        self.status_label = ctk.CTkLabel(
            status,
            text="●  Ready",
            text_color=GREEN,
            font=("Segoe UI", 10, "bold")
        )

        self.status_label.pack(side="left")

        ctk.CTkLabel(
            status,
            text="Python backend   •   NexLang",
            text_color="#71869F",
            font=("Segoe UI", 10)
        ).pack(side="right")

    # ==========================================
    # NEW FILE
    # ==========================================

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

    # ==========================================
    # OPEN FILE
    # ==========================================

    def open_file(self):

        path = filedialog.askopenfilename(
            filetypes=[
                ("NexLang Files", "*.mini"),
                ("Text Files", "*.txt"),
                ("All Files", "*.*"),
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

    # ==========================================
    # SAVE FILE
    # ==========================================

    def save_file(self):

        path = self.current_file

        if not path:

            path = filedialog.asksaveasfilename(
                defaultextension=".mini",
                filetypes=[
                    ("NexLang Files", "*.mini"),
                    ("All Files", "*.*"),
                ],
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

    # ==========================================
    # COMPILER EXECUTION
    # ==========================================

    def run_compiler(self):

        source_code = self.editor.get_code()

        self.output_panel.clear()

        logs = []

        self.status_label.configure(
            text="●  Compiling...",
            text_color=ACCENT
        )

        try:

            # 1. Lexical Analysis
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

            # 2. Syntax Analysis
            logs.append("\n[2] Syntax Analysis")

            parser = Parser(tokens)

            ast = parser.parse()

            self.tree_viewer.update_tree(ast)

            logs.append("Syntax Analysis Successful!")

            # 3. Semantic Analysis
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

            # 4. TAC Generation
            logs.append("\n[4] Intermediate Code Generation")

            tac_generator = TACGenerator()

            instructions = tac_generator.generate(ast)

            self.tac_viewer.update_tac(instructions)

            logs.append("Three Address Code Generated!")

            # 5. Code Generation
            logs.append("\n[5] Code Generation")

            code_generator = CodeGenerator()

            generated_code = code_generator.generate(
                instructions
            )

            logs.append("Code Generation Successful!")

            # 6. Program Execution
            logs.append("\n[6] Program Execution")

            executor = ProgramExecutor()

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

            self.output_panel.show_errors(
                "No errors found."
            )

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

            self.output_panel.show_logs(
                "\n".join(logs)
            )


# ==========================================
# APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":

    app = NexLangIDE()

    app.mainloop()
