
import customtkinter as ctk
import tkinter as tk
import re


class CodeEditor(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.line_numbers = tk.Text(
            self,
            width=4,
            padx=8,
            font=("Consolas", 14),
            bg="#20232b",
            fg="#858b98",
            relief="flat",
            state="disabled",
            wrap="none"
        )
        self.line_numbers.pack(side="left", fill="y")

        self.text = ctk.CTkTextbox(
            self,
            font=("Consolas", 14),
            wrap="none",
            activate_scrollbars=True,
            undo=True
        )
        self.text.pack(side="left", fill="both", expand=True)

        self.widget = self.text._textbox

        self.widget.configure(
            background="#282c34",
            foreground="#abb2bf",
            insertbackground="white",
            selectbackground="#3e4451",
            borderwidth=0,
            padx=10,
            pady=10
        )

        self.widget.tag_configure("keyword", foreground="#c678dd")
        self.widget.tag_configure("number", foreground="#d19a66")
        self.widget.tag_configure("string", foreground="#98c379")
        self.widget.tag_configure("comment", foreground="#5c6370")

        self.widget.bind("<KeyRelease>", self.on_change)
        self.widget.bind("<MouseWheel>", self.update_line_numbers)

        self.set_code(
            "START\n\n"
            "LET x = 10\n"
            "LET y = 20\n\n"
            "LET result = x + y\n"
            "PRINT result\n\n"
            "END\n"
        )

    def get_code(self):
        return self.widget.get("1.0", "end-1c")

    def set_code(self, code):
        self.widget.delete("1.0", "end")
        self.widget.insert("1.0", code)
        self.highlight()
        self.update_line_numbers()

    def on_change(self, event=None):
        self.highlight()
        self.update_line_numbers()

    def update_line_numbers(self, event=None):
        line_count = int(self.widget.index("end-1c").split(".")[0])

        self.line_numbers.configure(state="normal")
        self.line_numbers.delete("1.0", "end")

        numbers = "\n".join(str(i) for i in range(1, line_count + 1))
        self.line_numbers.insert("1.0", numbers)

        self.line_numbers.configure(state="disabled")

        self.line_numbers.yview_moveto(
            self.widget.yview()[0]
        )

    def highlight(self):
        content = self.get_code()

        for tag in ("keyword", "number", "string", "comment"):
            self.widget.tag_remove(tag, "1.0", "end")

        keywords = ["START", "END", "LET", "PRINT"]

        for keyword in keywords:
            for match in re.finditer(
                rf"\b{keyword}\b", content
            ):
                start = f"1.0+{match.start()}c"
                end = f"1.0+{match.end()}c"
                self.widget.tag_add("keyword", start, end)

        for match in re.finditer(r"\b\d+(\.\d+)?\b", content):
            self.widget.tag_add(
                "number",
                f"1.0+{match.start()}c",
                f"1.0+{match.end()}c"
            )

        for match in re.finditer(r'"[^"]*"', content):
            self.widget.tag_add(
                "string",
                f"1.0+{match.start()}c",
                f"1.0+{match.end()}c"
            )

        for match in re.finditer(r"#[^\n]*", content):
            self.widget.tag_add(
                "comment",
                f"1.0+{match.start()}c",
                f"1.0+{match.end()}c"
            )
