import customtkinter as ctk
import tkinter as tk
import re


class CodeEditor(ctk.CTkFrame):
    """NexLang source editor with synchronized line numbers and highlighting."""

    COLORS = {
        "keyword": "#C4A7FF",
        "logical": "#F0ABFC",
        "number": "#FBBF24",
        "string": "#86EFAC",
        "comment": "#71839B",
        "operator": "#67D5F5",
    }

    def __init__(self, master, **kwargs):
        super().__init__(
            master,
            fg_color="#111B2A",
            corner_radius=10,
            border_width=1,
            border_color="#26364B",
            **kwargs
        )

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.line_numbers = tk.Text(
            self,
            width=4,
            padx=10,
            pady=16,
            font=("Cascadia Code", 12),
            bg="#111B2A",
            fg="#60738C",
            relief="flat",
            borderwidth=0,
            state="disabled",
            wrap="none",
            takefocus=0,
            highlightthickness=0,
            selectbackground="#111B2A",
        )
        self.line_numbers.grid(row=0, column=0, sticky="ns")

        self.text = ctk.CTkTextbox(
            self,
            font=("Cascadia Code", 13),
            wrap="none",
            activate_scrollbars=True,
            undo=True,
            corner_radius=0,
            fg_color="#111B2A",
            text_color="#DCE7F5",
            scrollbar_button_color="#34465F",
            scrollbar_button_hover_color="#4B6688",
        )
        self.text.grid(row=0, column=1, sticky="nsew")
        self.widget = self.text._textbox

        self.widget.configure(
            background="#111B2A",
            foreground="#DCE7F5",
            insertbackground="#67D5F5",
            selectbackground="#244B70",
            selectforeground="#FFFFFF",
            borderwidth=0,
            padx=12,
            pady=16,
            font=("Cascadia Code", 13),
            tabs=("4c"),
            highlightthickness=0,
            wrap="none",
        )

        for tag, color in self.COLORS.items():
            self.widget.tag_configure(tag, foreground=color)

        self.widget.tag_configure(
            "current_line",
            background="#17263A",
        )
        self.widget.tag_lower("current_line")

        self.widget.bind("<KeyRelease>", self.on_change)
        self.widget.bind("<ButtonRelease-1>", self.update_current_line)
        self.widget.bind("<MouseWheel>", self._schedule_line_sync)
        self.widget.bind("<Configure>", self._schedule_line_sync)
        self.widget.bind("<Tab>", self.insert_spaces)
        self.widget.bind("<Return>", self.on_enter)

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
            "PRINT x < y AND y > 15\n"
            "PRINT NOT x > y\n"
            "\n"
            "END\n"
        )

    def get_code(self):
        return self.widget.get("1.0", "end-1c")

    def set_code(self, code):
        self.widget.delete("1.0", "end")
        self.widget.insert("1.0", code)
        self.highlight()
        self.update_line_numbers()
        self.update_current_line()

    def insert_spaces(self, event=None):
        self.widget.insert("insert", "    ")
        return "break"

    def on_enter(self, event=None):
        self.after(1, self.update_line_numbers)
        self.after(1, self.highlight)
        return None

    def on_change(self, event=None):
        self.highlight()
        self.update_line_numbers()
        self.update_current_line()

    def _schedule_line_sync(self, event=None):
        self.after_idle(self.update_line_numbers)

    def update_line_numbers(self, event=None):
        try:
            last_line = int(self.widget.index("end-1c").split(".")[0])
            visible_top = self.widget.yview()[0]

            self.line_numbers.configure(state="normal")
            self.line_numbers.delete("1.0", "end")
            self.line_numbers.insert(
                "1.0",
                "\n".join(str(i) for i in range(1, last_line + 1))
            )
            self.line_numbers.configure(state="disabled")
            self.line_numbers.yview_moveto(visible_top)
        except tk.TclError:
            pass

    def update_current_line(self, event=None):
        self.widget.tag_remove("current_line", "1.0", "end")
        current = self.widget.index("insert").split(".")[0]
        self.widget.tag_add("current_line", f"{current}.0", f"{current}.end")
        self.widget.tag_lower("current_line")

    def highlight(self):
        content = self.get_code()

        for tag in self.COLORS:
            self.widget.tag_remove(tag, "1.0", "end")

        patterns = [
            ("comment", r"#[^\n]*"),
            ("string", r'"[^"\n]*"|\'[^\'\n]*\''),
            ("logical", r"\b(?:AND|OR|NOT)\b"),
            ("keyword", r"\b(?:START|END|LET|PRINT)\b"),
            ("number", r"\b\d+(?:\.\d+)?\b"),
            ("operator", r"<=|>=|==|!=|[+\-*/%=<>()]"),
        ]

        # Apply comments and strings first; later keyword/operator tags are
        # prevented from overriding them by skipping matches inside them.
        protected = []
        for tag, pattern in patterns[:2]:
            for match in re.finditer(pattern, content):
                self.widget.tag_add(
                    tag,
                    f"1.0+{match.start()}c",
                    f"1.0+{match.end()}c",
                )
                protected.append((match.start(), match.end()))

        def is_protected(start, end):
            return any(start < p_end and end > p_start for p_start, p_end in protected)

        for tag, pattern in patterns[2:]:
            for match in re.finditer(pattern, content):
                if is_protected(match.start(), match.end()):
                    continue
                self.widget.tag_add(
                    tag,
                    f"1.0+{match.start()}c",
                    f"1.0+{match.end()}c",
                )
