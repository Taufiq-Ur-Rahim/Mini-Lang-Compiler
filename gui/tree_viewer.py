
import tkinter as tk
from tkinter import ttk
import customtkinter as ctk


class TreeViewer(ctk.CTkFrame):

    COLORS = {
        "program": "#2563EB",
        "statement": "#7C3AED",
        "operator": "#D97706",
        "identifier": "#0891B2",
        "number": "#059669",
        "default": "#475569"
    }

    TEXT_COLOR = "#FFFFFF"
    LINE_COLOR = "#22C55E"
    BG_COLOR = "#1E222A"

    MIN_ZOOM = 0.15
    MAX_ZOOM = 2.0
    ZOOM_STEP = 0.1

    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color=self.BG_COLOR, **kwargs)

        self.root_node = None
        self.zoom = 1.0

        self.fullscreen_window = None
        self.fullscreen_canvas = None
        self.fullscreen_zoom_value = 1.35

        self.create_toolbar()
        self.create_canvas()

    # ---------------------------------------
    # TOOLBAR
    # ---------------------------------------

    def create_toolbar(self):

        toolbar = ctk.CTkFrame(
            self,
            fg_color="#252B36",
            corner_radius=8
        )
        toolbar.pack(fill="x", padx=8, pady=8)

        ctk.CTkLabel(
            toolbar,
            text="Syntax Tree",
            font=("Segoe UI", 15, "bold")
        ).pack(side="left", padx=12, pady=8)

        ctk.CTkButton(
            toolbar,
            text="−",
            width=35,
            command=lambda: self.change_zoom(-self.ZOOM_STEP)
        ).pack(side="right", padx=3)

        ctk.CTkButton(
            toolbar,
            text="+",
            width=35,
            command=lambda: self.change_zoom(self.ZOOM_STEP)
        ).pack(side="right", padx=3)

        ctk.CTkButton(
            toolbar,
            text="Reset",
            width=60,
            command=self.reset_zoom
        ).pack(side="right", padx=3)

        ctk.CTkButton(
            toolbar,
            text="⛶ Open Full Screen Tree",
            width=190,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            command=self.open_fullscreen_tree
        ).pack(side="right", padx=8)

    # ---------------------------------------
    # MAIN CANVAS
    # ---------------------------------------

    def create_canvas(self):

        frame = ctk.CTkFrame(
            self,
            fg_color=self.BG_COLOR
        )
        frame.pack(fill="both", expand=True, padx=5, pady=5)

        self.canvas = tk.Canvas(
            frame,
            bg=self.BG_COLOR,
            highlightthickness=0
        )

        x_scroll = ttk.Scrollbar(
            frame,
            orient="horizontal",
            command=self.canvas.xview
        )

        y_scroll = ttk.Scrollbar(
            frame,
            orient="vertical",
            command=self.canvas.yview
        )

        self.canvas.configure(
            xscrollcommand=x_scroll.set,
            yscrollcommand=y_scroll.set
        )

        self.canvas.pack(side="left", fill="both", expand=True)
        y_scroll.pack(side="right", fill="y")
        x_scroll.pack(side="bottom", fill="x")

    # ---------------------------------------
    # AST CONVERSION
    # ---------------------------------------

    def build_tree(self, node):

        if node is None:
            return None

        name = type(node).__name__

        if name == "Program":

            children = [
                self.build_tree(statement)
                for statement in node.statements
            ]

            return self.make_node(
                "PROGRAM",
                "Complete NexLang program",
                "program",
                children
            )

        elif name == "LetStatement":

            return self.make_node(
                "LET",
                f"Declare variable: {node.name}",
                "statement",
                [
                    self.make_node(
                        str(node.name),
                        "Variable name",
                        "identifier"
                    ),
                    self.build_tree(node.expression)
                ]
            )

        elif name == "PrintStatement":

            return self.make_node(
                "PRINT",
                "Display output on screen",
                "statement",
                [self.build_tree(node.expression)]
            )

        elif name == "BinaryOperation":

            return self.make_node(
                str(node.operator),
                f"Operation: {node.operator}",
                "operator",
                [
                    self.build_tree(node.left),
                    self.build_tree(node.right)
                ]
            )

        elif name == "UnaryOperation":

            return self.make_node(
                str(node.operator),
                "Unary operation",
                "operator",
                [self.build_tree(node.operand)]
            )

        elif name == "Number":

            return self.make_node(
                str(node.value),
                "Numeric value",
                "number"
            )

        elif name == "Identifier":

            return self.make_node(
                str(node.name),
                "Variable reference",
                "identifier"
            )

        return self.make_node(
            name.upper(),
            "Syntax element",
            "default"
        )

    def make_node(self, label, explanation, category, children=None):

        return {
            "label": str(label),
            "explanation": explanation,
            "category": category,
            "children": children or []
        }

    # ---------------------------------------
    # TREE LAYOUT
    # ---------------------------------------

    def calculate_width(self, node):

        children = node["children"]

        if not children:
            return 1

        return sum(
            self.calculate_width(child)
            for child in children
        )

    def get_depth(self, node):

        children = node["children"]

        if not children:
            return 1

        return 1 + max(
            self.get_depth(child)
            for child in children
        )

    def node_dimensions(self, node, scale):

        label = node["label"]

        width = max(76, len(label) * 11 + 30) * scale
        height = 58 * scale

        return width, height

    # ---------------------------------------
    # DRAW TREE
    # ---------------------------------------

    def draw_node(
        self,
        canvas,
        node,
        x,
        y,
        scale,
        gap_x,
        gap_y,
        positions
    ):

        children = node["children"]

        width, height = self.node_dimensions(node, scale)

        positions.append((node, x, y, width, height))

        if children:

            child_widths = [
                self.calculate_width(child)
                for child in children
            ]

            total_width = sum(child_widths) * gap_x
            current_x = x - total_width / 2

            for child, child_units in zip(children, child_widths):

                child_center = (
                    current_x + child_units * gap_x / 2
                )

                child_y = y + gap_y

                child_node_width, child_node_height = (
                    self.node_dimensions(child, scale)
                )

                canvas.create_line(
                    x,
                    y + height / 2,
                    child_center,
                    child_y - child_node_height / 2,
                    fill=self.LINE_COLOR,
                    width=max(1, 2 * scale),
                    smooth=True
                )

                self.draw_node(
                    canvas,
                    child,
                    child_center,
                    child_y,
                    scale,
                    gap_x,
                    gap_y,
                    positions
                )

                current_x += child_units * gap_x

    def render_tree(self, canvas, scale, full_screen=False):

        canvas.delete("all")

        if self.root_node is None:

            canvas.create_text(
                300,
                150,
                text="Run your NexLang program to generate the Syntax Tree",
                fill="#AAB4C5",
                font=("Segoe UI", 14)
            )
            return

        units = self.calculate_width(self.root_node)
        depth = self.get_depth(self.root_node)

        gap_x = (180 if full_screen else 125) * scale
        gap_y = (155 if full_screen else 125) * scale

        total_width = max(
            900 * scale,
            units * gap_x + 200
        )

        total_height = max(
            500 * scale,
            depth * gap_y + 180
        )

        center_x = total_width / 2
        start_y = 90 * scale

        canvas.configure(
            scrollregion=(0, 0, total_width, total_height)
        )

        positions = []

        self.draw_node(
            canvas,
            self.root_node,
            center_x,
            start_y,
            scale,
            gap_x,
            gap_y,
            positions
        )

        # Draw nodes after connecting lines
        for node, x, y, width, height in positions:

            color = self.COLORS.get(
                node["category"],
                self.COLORS["default"]
            )

            canvas.create_oval(
                x - width / 2,
                y - height / 2,
                x + width / 2,
                y + height / 2,
                fill=color,
                outline="#FFFFFF",
                width=max(1, 2 * scale)
            )

            canvas.create_text(
                x,
                y - 5 * scale,
                text=node["label"],
                fill=self.TEXT_COLOR,
                font=(
                    "Segoe UI",
                    max(6, int(12 * scale)),
                    "bold"
                ),
                width=max(20, width - 12 * scale)
            )

            canvas.create_text(
                x,
                y + height / 2 + 18 * scale,
                text=node["explanation"],
                fill="#CBD5E1",
                font=(
                    "Segoe UI",
                    max(6, int(9 * scale))
                ),
                width=max(50, width + 65 * scale)
            )

    # ---------------------------------------
    # UPDATE TREE
    # ---------------------------------------

    def update_tree(self, ast):

        if ast is None:
            return

        self.root_node = self.build_tree(ast)

        self.redraw_tree()

        if (
            self.fullscreen_window is not None
            and self.fullscreen_window.winfo_exists()
        ):
            self.render_tree(
                self.fullscreen_canvas,
                self.fullscreen_zoom_value,
                full_screen=True
            )

    def redraw_tree(self):

        if not hasattr(self, "canvas"):
            return

        self.render_tree(
            self.canvas,
            self.zoom,
            full_screen=False
        )

    # ---------------------------------------
    # NORMAL VIEW ZOOM
    # ---------------------------------------

    def change_zoom(self, amount):

        self.zoom = max(
            self.MIN_ZOOM,
            min(self.MAX_ZOOM, self.zoom + amount)
        )

        self.redraw_tree()

    def reset_zoom(self):

        self.zoom = 1.0
        self.redraw_tree()

    # ---------------------------------------
    # FULL SCREEN WINDOW
    # ---------------------------------------

    def open_fullscreen_tree(self):

        if self.root_node is None:
            return

        if (
            self.fullscreen_window is not None
            and self.fullscreen_window.winfo_exists()
        ):
            self.fullscreen_window.lift()
            return

        window = ctk.CTkToplevel(self)
        self.fullscreen_window = window

        window.title("NexLang - Complete Syntax Tree")
        window.configure(fg_color=self.BG_COLOR)
        window.state("zoomed")

        header = ctk.CTkFrame(
            window,
            fg_color="#252B36",
            corner_radius=10
        )
        header.pack(fill="x", padx=15, pady=12)

        ctk.CTkLabel(
            header,
            text="NexLang - Complete Syntax Tree",
            font=("Segoe UI", 24, "bold")
        ).pack(side="left", padx=20, pady=12)

        ctk.CTkButton(
            header,
            text="− Zoom Out",
            width=100,
            command=lambda: self.fullscreen_zoom(-self.ZOOM_STEP)
        ).pack(side="right", padx=5)

        ctk.CTkButton(
            header,
            text="+ Zoom In",
            width=100,
            command=lambda: self.fullscreen_zoom(self.ZOOM_STEP)
        ).pack(side="right", padx=5)

        ctk.CTkButton(
            header,
            text="Reset Zoom",
            width=100,
            command=self.fullscreen_reset_zoom
        ).pack(side="right", padx=5)

        ctk.CTkButton(
            header,
            text="Close",
            width=80,
            fg_color="#DC2626",
            hover_color="#B91C1C",
            command=window.destroy
        ).pack(side="right", padx=15)

        frame = ctk.CTkFrame(
            window,
            fg_color=self.BG_COLOR
        )
        frame.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=(0, 15)
        )

        self.fullscreen_canvas = tk.Canvas(
            frame,
            bg=self.BG_COLOR,
            highlightthickness=0
        )

        x_scroll = ttk.Scrollbar(
            frame,
            orient="horizontal",
            command=self.fullscreen_canvas.xview
        )

        y_scroll = ttk.Scrollbar(
            frame,
            orient="vertical",
            command=self.fullscreen_canvas.yview
        )

        self.fullscreen_canvas.configure(
            xscrollcommand=x_scroll.set,
            yscrollcommand=y_scroll.set
        )

        self.fullscreen_canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        y_scroll.pack(side="right", fill="y")
        x_scroll.pack(side="bottom", fill="x")

        self.fullscreen_zoom_value = 1.35

        self.render_tree(
            self.fullscreen_canvas,
            self.fullscreen_zoom_value,
            full_screen=True
        )

        window.bind(
            "<Escape>",
            lambda event: window.destroy()
        )

        window.protocol(
            "WM_DELETE_WINDOW",
            window.destroy
        )

    # ---------------------------------------
    # FULL SCREEN ZOOM
    # ---------------------------------------

    def fullscreen_zoom(self, amount):

        self.fullscreen_zoom_value = max(
            self.MIN_ZOOM,
            min(self.MAX_ZOOM, self.fullscreen_zoom_value + amount)
        )

        if (
            self.fullscreen_canvas is not None
            and self.fullscreen_canvas.winfo_exists()
        ):
            self.render_tree(
                self.fullscreen_canvas,
                self.fullscreen_zoom_value,
                full_screen=True
            )

    def fullscreen_reset_zoom(self):

        self.fullscreen_zoom_value = 1.35

        if (
            self.fullscreen_canvas is not None
            and self.fullscreen_canvas.winfo_exists()
        ):
            self.render_tree(
                self.fullscreen_canvas,
                self.fullscreen_zoom_value,
                full_screen=True
            )
