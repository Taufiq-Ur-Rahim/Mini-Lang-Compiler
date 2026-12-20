
import customtkinter as ctk
import tkinter as tk
import re


class CodeEditor(ctk.CTkFrame):

    def __init__(self, master, **kwargs):
        super().__init__(
            master,
            fg_color="#151F2E",
            corner_radius=9,
            **kwargs
        )

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # LINE NUMBERS
        self.line_numbers = tk.Text(
            self,
            width=5,
            padx=10,
            pady=12,
            font=("Consolas", 13),
            bg="#151F2E",
            fg="#64748B",
            relief="flat",
            borderwidth=0,
            state="disabled",
            wrap="none",
            takefocus=0
        )

        self.line_numbers.grid(
            row=0,
            column=0,
            sticky="ns"
        )

        # SOURCE CODE EDITOR
        self.text = ctk.CTkTextbox(
            self,
            font=("Consolas", 14),
            wrap="none",
            activate_scrollbars=True,
            undo=True,
            corner_radius=0,
            fg_color="#151F2E",
            text_color="#DCE6F2",
            scrollbar_button_color="#334155",
            scrollbar_button_hover_color="#475569"
        )

        self.text.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        self.widget = self.text._textbox

        self.widget.configure(
            background="#151F2E",
            foreground="#DCE6F2",
            insertbackground="#38BDF8",
            selectbackground="#264B70",
            selectforeground="#FFFFFF",
            borderwidth=0,
            padx=12,
            pady=12,
            font=("Consolas", 14),
            tabs=("4c")
        )

        # SYNTAX COLORS
        self.widget.tag_configure(
            "keyword",
            foreground="#C084FC"
        )

        self.widget.tag_configure(
            "number",
            foreground="#FBBF24"
        )

        self.widget.tag_configure(
            "string",
            foreground="#86EFAC"
        )

        self.widget.tag_configure(
            "comment",
            foreground="#64748B"
        )

        self.widget.tag_configure(
            "operator",
            foreground="#38BDF8"
        )

        # EVENTS
        self.widget.bind("<KeyRelease>", self.on_change)
        self.widget.bind("<MouseWheel>", self.update_line_numbers)

        self.set_code(
            "START\n"
            "\n"
            "# Welcome to NexLang IDE\n"
            "\n"
            "LET x = 10\n"
            "LET y = 20\n"
            "\n"
            "LET sum = x + y\n"
            "LET product = x * y\n"
            "\n"
            "PRINT sum\n"
            "PRINT product\n"
            "\n"
            "END\n"
        )

    # GET SOURCE CODE
    def get_code(self):
        return self.widget.get("1.0", "end-1c")

    # SET SOURCE CODE
    def set_code(self, code):
        self.widget.delete("1.0", "end")
        self.widget.insert("1.0", code)

        self.highlight()
        self.update_line_numbers()

    # HANDLE CHANGES
    def on_change(self, event=None):
        self.highlight()
        self.update_line_numbers()

    # UPDATE LINE NUMBERS
    def update_line_numbers(self, event=None):

        line_count = int(
            self.widget.index("end-1c").split(".")[0]
        )

        numbers = "\n".join(
            str(i) for i in range(1, line_count + 1)
        )

        self.line_numbers.configure(state="normal")
        self.line_numbers.delete("1.0", "end")
        self.line_numbers.insert("1.0", numbers)
        self.line_numbers.configure(state="disabled")

        self.line_numbers.yview_moveto(
            self.widget.yview()[0]
        )

    # SYNTAX HIGHLIGHTING
    def highlight(self):

        content = self.get_code()

        tags = [
            "keyword",
            "number",
            "string",
            "comment",
            "operator"
        ]

        for tag in tags:
            self.widget.tag_remove(tag, "1.0", "end")

        # KEYWORDS
        keywords = ["START", "END", "LET", "PRINT"]

        for keyword in keywords:

            pattern = rf"\b{keyword}\b"

            for match in re.finditer(pattern, content):

                self.widget.tag_add(
                    "keyword",
                    f"1.0+{match.start()}c",
                    f"1.0+{match.end()}c"
                )

        # NUMBERS
        for match in re.finditer(
            r"\b\d+(\.\d+)?\b",
            content
        ):
            self.widget.tag_add(
                "number",
                f"1.0+{match.start()}c",
                f"1.0+{match.end()}c"
            )

        # STRINGS
        for match in re.finditer(
            r'"[^"]*"',
            content
        ):
            self.widget.tag_add(
                "string",
                f"1.0+{match.start()}c",
                f"1.0+{match.end()}c"
            )

        # COMMENTS
        for match in re.finditer(
            r"#[^\n]*",
            content
        ):
            self.widget.tag_add(
                "comment",
                f"1.0+{match.start()}c",
                f"1.0+{match.end()}c"
            )

        # OPERATORS
        for match in re.finditer(
            r"[+\-*/%=()]",
            content
        ):
            self.widget.tag_add(
                "operator",
                f"1.0+{match.start()}c",
                f"1.0+{match.end()}c"
            )
