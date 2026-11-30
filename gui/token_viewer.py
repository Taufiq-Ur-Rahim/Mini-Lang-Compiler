
import customtkinter as ctk
from tkinter import ttk


class TokenViewer(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.tree = ttk.Treeview(
            self,
            columns=("Type", "Value", "Line", "Column"),
            show="headings"
        )

        for col in ("Type", "Value", "Line", "Column"):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100, anchor="center")

        self.tree.pack(fill="both", expand=True, padx=5, pady=5)

    def update_tokens(self, tokens):
        self.tree.delete(*self.tree.get_children())

        for token in tokens:
            self.tree.insert(
                "",
                "end",
                values=(
                    getattr(token.type, "name", str(token.type)),
                    token.value,
                    token.line,
                    token.column
                )
            )
