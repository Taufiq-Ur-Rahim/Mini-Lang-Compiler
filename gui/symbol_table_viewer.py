
import customtkinter as ctk
from tkinter import ttk


class SymbolTableViewer(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.tree = ttk.Treeview(
            self,
            columns=("Variable", "Value"),
            show="headings"
        )

        self.tree.heading("Variable", text="Variable")
        self.tree.heading("Value", text="Value")

        self.tree.column("Variable", width=130)
        self.tree.column("Value", width=130)

        self.tree.pack(fill="both", expand=True, padx=5, pady=5)

    def update_symbols(self, symbols):
        self.tree.delete(*self.tree.get_children())

        if hasattr(symbols, "symbols"):
            symbols = symbols.symbols

        if not isinstance(symbols, dict):
            return

        for name, value in symbols.items():
            self.tree.insert(
                "",
                "end",
                values=(name, value)
            )
