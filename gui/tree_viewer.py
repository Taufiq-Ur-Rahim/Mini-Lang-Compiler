
import customtkinter as ctk
from tkinter import ttk
from dataclasses import fields, is_dataclass


class TreeViewer(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.tree = ttk.Treeview(self, show="tree")

        self.tree.pack(fill="both", expand=True, padx=5, pady=5)

    def update_tree(self, ast):
        self.tree.delete(*self.tree.get_children())

        if ast is not None:
            self.add_node("", ast)

    def add_node(self, parent, node):
        if node is None:
            return

        if isinstance(node, (str, int, float, bool)):
            self.tree.insert(parent, "end", text=str(node))
            return

        if isinstance(node, (list, tuple)):
            item = self.tree.insert(
                parent, "end", text="Statements"
            )
            for child in node:
                self.add_node(item, child)
            return

        if is_dataclass(node):
            label = type(node).__name__
            item = self.tree.insert(
                parent, "end", text=label
            )

            for field in fields(node):
                value = getattr(node, field.name)

                child = self.tree.insert(
                    item, "end", text=field.name
                )

                self.add_node(child, value)

            return

        self.tree.insert(parent, "end", text=str(node))
