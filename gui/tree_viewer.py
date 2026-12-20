
import customtkinter as ctk
import tkinter as tk


class TreeViewer(ctk.CTkFrame):

    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.configure(fg_color="#252a33")

        self.current_ast = None
        self.zoom = 1.0

        self.colors = {
            "program": "#42BDB2",
            "statement": "#62A9E5",
            "operator": "#E6AE58",
            "identifier": "#83C77B",
            "number": "#B99AE8",
            "default": "#DCE1E8"
        }

        # Toolbar
        toolbar = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        toolbar.pack(fill="x", padx=8, pady=5)

        ctk.CTkLabel(
            toolbar,
            text="SYNTAX TREE",
            text_color="#83B8D9",
            font=("Segoe UI", 11, "bold")
        ).pack(side="left")

        ctk.CTkButton(
            toolbar,
            text="−",
            width=30,
            height=27,
            command=lambda: self.change_zoom(-0.1)
        ).pack(side="right", padx=2)

        ctk.CTkButton(
            toolbar,
            text="+",
            width=30,
            height=27,
            command=lambda: self.change_zoom(0.1)
        ).pack(side="right", padx=2)

        ctk.CTkButton(
            toolbar,
            text="Reset",
            width=48,
            height=27,
            command=self.reset_zoom
        ).pack(side="right", padx=4)

        # Canvas and scrollbars
        body = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        body.pack(fill="both", expand=True)

        self.canvas = tk.Canvas(
            body,
            bg="#252a33",
            highlightthickness=0
        )

        self.v_scroll = tk.Scrollbar(
            body,
            orient="vertical",
            command=self.canvas.yview
        )

        self.h_scroll = tk.Scrollbar(
            body,
            orient="horizontal",
            command=self.canvas.xview
        )

        self.canvas.configure(
            yscrollcommand=self.v_scroll.set,
            xscrollcommand=self.h_scroll.set
        )

        self.canvas.grid(row=0, column=0, sticky="nsew")
        self.v_scroll.grid(row=0, column=1, sticky="ns")
        self.h_scroll.grid(row=1, column=0, sticky="ew")

        body.grid_rowconfigure(0, weight=1)
        body.grid_columnconfigure(0, weight=1)

        self.canvas.bind(
            "<Configure>",
            self.on_resize
        )

    # Convert AST to visual tree
    def build_tree(self, node):

        if node is None:
            return None

        name = type(node).__name__

        if name == "Program":
            return self.make_node(
                "PROGRAM", "Main program", "program",
                [self.build_tree(x) for x in node.statements]
            )

        if name == "LetStatement":
            return self.make_node(
                "LET", f"Assignment: {node.name}", "statement",
                [self.build_tree(node.expression)]
            )

        if name == "PrintStatement":
            return self.make_node(
                "PRINT", "Display output", "statement",
                [self.build_tree(node.expression)]
            )

        if name == "BinaryOperation":

            descriptions = {
                "+": "Addition",
                "-": "Subtraction",
                "*": "Multiplication",
                "/": "Division",
                "%": "Modulus",
                ">": "Greater than",
                "<": "Less than",
                ">=": "Greater or equal",
                "<=": "Less or equal",
                "==": "Equal to",
                "!=": "Not equal",
                "AND": "Logical AND",
                "OR": "Logical OR"
            }

            op = str(node.operator)

            return self.make_node(
                op,
                descriptions.get(op, "Operation"),
                "operator",
                [
                    self.build_tree(node.left),
                    self.build_tree(node.right)
                ]
            )

        if name == "UnaryOperation":
            op = str(node.operator)

            descriptions = {
                "NOT": "Logical NOT",
                "-": "Unary minus",
                "+": "Unary plus"
            }

            return self.make_node(
                op,
                descriptions.get(op, "Unary operation"),
                "operator",
                [self.build_tree(node.operand)]
            )

        if name == "Number":
            return self.make_node(
                str(node.value),
                "Number value",
                "number"
            )

        if name == "Identifier":
            return self.make_node(
                str(node.name),
                "Variable",
                "identifier"
            )

        return self.make_node(name, "AST node", "default")

    def make_node(self, label, hint, kind, children=None):
        return {
            "label": label,
            "hint": hint,
            "kind": kind,
            "children": children or []
        }

    # Calculate width of each subtree
    def calculate_width(self, node):

        children = node["children"]

        if not children:
            return 1

        return sum(
            self.calculate_width(child)
            for child in children
        )

    def get_depth(self, node):

        if not node["children"]:
            return 0

        return 1 + max(
            self.get_depth(child)
            for child in node["children"]
        )

    # Calculate node dimensions
    def node_dimensions(self, node):

        font_size = int(15 * self.zoom)

        width = max(
            42 * self.zoom,
            len(node["label"]) * font_size * 0.65 + 28 * self.zoom
        )

        height = 48 * self.zoom

        return width, height

    # Draw nodes and connections
    def draw_node(self, node, x, y, gap_x, gap_y):

        children = node["children"]

        width, height = self.node_dimensions(node)

        if children:

            child_widths = [
                self.calculate_width(child)
                for child in children
            ]

            total_width = sum(child_widths) * gap_x

            current_x = x - total_width / 2

            for child, child_units in zip(children, child_widths):

                child_x = current_x + child_units * gap_x / 2
                child_y = y + gap_y

                child_node_width, child_height = (
                    self.node_dimensions(child)
                )

                # Connection line
                self.canvas.create_line(
                    x,
                    y + height / 2,
                    child_x,
                    child_y - child_height / 2,
                    fill="#648E54",
                    width=2
                )

                self.draw_node(
                    child,
                    child_x,
                    child_y,
                    gap_x,
                    gap_y
                )

                current_x += child_units * gap_x

        # Node color
        color = self.colors.get(
            node["kind"],
            self.colors["default"]
        )

        # Oval node
        self.canvas.create_oval(
            x - width / 2,
            y - height / 2,
            x + width / 2,
            y + height / 2,
            fill="#303B4A",
            outline=color,
            width=2
        )

        # Label inside node
        self.canvas.create_text(
            x,
            y,
            text=node["label"],
            fill=color,
            font=("Segoe UI", int(15 * self.zoom), "bold")
        )

        # Explanation below node
        self.canvas.create_text(
            x,
            y + height / 2 + 14 * self.zoom,
            text=node["hint"],
            fill="#AAB8C9",
            font=("Segoe UI", max(8, int(9 * self.zoom)))
        )

    # Render complete tree
    def update_tree(self, ast):

        self.current_ast = ast
        self.redraw_tree()

    def on_resize(self, event):

        if self.current_ast is not None:
            self.after_idle(self.redraw_tree)

    def change_zoom(self, amount):

        self.zoom = max(
            0.55,
            min(1.6, self.zoom + amount)
        )

        self.redraw_tree()

    def reset_zoom(self):

        self.zoom = 1.0
        self.redraw_tree()

    def redraw_tree(self):

        if self.current_ast is None:
            self.canvas.delete("all")
            return

        self.canvas.delete("all")

        tree = self.build_tree(self.current_ast)

        self.canvas.update_idletasks()

        visible_width = max(
            self.canvas.winfo_width(), 300
        )

        visible_height = max(
            self.canvas.winfo_height(), 250
        )

        units = self.calculate_width(tree)
        depth = self.get_depth(tree)

        # Layout dimensions
        gap_x = 125 * self.zoom
        gap_y = 125 * self.zoom

        required_width = max(
            visible_width,
            units * gap_x + 100
        )

        required_height = max(
            visible_height,
            (depth + 1) * gap_y + 100
        )

        # Center the tree
        root_x = required_width / 2
        root_y = 65 * self.zoom

        self.draw_node(
            tree,
            root_x,
            root_y,
            gap_x,
            gap_y
        )

        self.canvas.configure(
            scrollregion=(
                0, 0,
                required_width,
                required_height
            )
        )

        self.canvas.xview_moveto(0)
        self.canvas.yview_moveto(0)
