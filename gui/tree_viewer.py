
import customtkinter as ctk
import tkinter.ttk as ttk


class TreeViewer(ctk.CTkFrame):

    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        style = ttk.Style()

        style.configure(
            "AST.Treeview",
            background="#252a33",
            foreground="#dce1e8",
            fieldbackground="#252a33",
            font=("Consolas", 11),
            rowheight=27,
            borderwidth=0
        )

        style.configure(
            "AST.Treeview.Heading",
            background="#343b49",
            foreground="#ffffff",
            font=("Arial", 10, "bold")
        )

        style.map(
            "AST.Treeview",
            background=[("selected", "#315a85")],
            foreground=[("selected", "#ffffff")]
        )

        self.tree = ttk.Treeview(
            self,
            show="tree",
            style="AST.Treeview"
        )

        self.scrollbar = ttk.Scrollbar(
            self,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(
            yscrollcommand=self.scrollbar.set
        )

        self.tree.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.scrollbar.pack(
            side="right",
            fill="y"
        )

    def update_tree(self, ast):

        self.tree.delete(*self.tree.get_children())

        if ast is None:
            self.tree.insert(
                "",
                "end",
                text="No Syntax Tree Available"
            )
            return

        self.add_node("", ast)

        # Automatically expand the tree
        self.expand_all("")

    def add_node(self, parent, value, field_name=None):

        if value is None:
            return

        # AST object
        if hasattr(value, "__dict__"):

            class_name = type(value).__name__

            if field_name:
                label = f"{field_name}: {class_name}"
            else:
                label = class_name

            item = self.tree.insert(
                parent,
                "end",
                text=label,
                open=True
            )

            for attribute, child_value in vars(value).items():

                self.add_node(
                    item,
                    child_value,
                    attribute
                )

            return

        # List or tuple of AST nodes
        if isinstance(value, (list, tuple)):

            label = field_name or "Items"

            item = self.tree.insert(
                parent,
                "end",
                text=f"{label} [{len(value)}]",
                open=True
            )

            for index, child in enumerate(value):

                self.add_node(
                    item,
                    child,
                    f"[{index}]"
                )

            return

        # Dictionary
        if isinstance(value, dict):

            item = self.tree.insert(
                parent,
                "end",
                text=field_name or "Dictionary",
                open=True
            )

            for key, child in value.items():

                self.add_node(
                    item,
                    child,
                    str(key)
                )

            return

        # Primitive values
        label = f"{field_name}: {value}" if field_name else str(value)

        self.tree.insert(
            parent,
            "end",
            text=label
        )

    def expand_all(self, parent):

        for item in self.tree.get_children(parent):

            self.tree.item(item, open=True)

            self.expand_all(item)
