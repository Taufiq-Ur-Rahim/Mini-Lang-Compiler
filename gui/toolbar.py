import customtkinter as ctk


class ToolBar(ctk.CTkFrame):
    """Compact IDE toolbar; callback API remains compatible with main_window."""

    def __init__(
        self,
        master,
        new_callback,
        open_callback,
        save_callback,
        run_callback,
        **kwargs
    ):
        super().__init__(
            master,
            fg_color="#1A2638",
            corner_radius=12,
            border_width=1,
            border_color="#2A3A50",
            height=62,
            **kwargs
        )

        self.new_callback = new_callback
        self.open_callback = open_callback
        self.save_callback = save_callback
        self.run_callback = run_callback

        self.grid_columnconfigure(4, weight=1)

        normal = {
            "height": 38,
            "corner_radius": 8,
            "font": ("Segoe UI", 12, "bold"),
            "fg_color": "#26364C",
            "hover_color": "#354B67",
            "text_color": "#E5EDF7",
            "border_width": 1,
            "border_color": "#354A63",
        }

        ctk.CTkButton(
            self, text="＋  New", command=self.new_callback,
            width=96, **normal
        ).grid(row=0, column=0, padx=(12, 5), pady=10)

        ctk.CTkButton(
            self, text="↗  Open", command=self.open_callback,
            width=100, **normal
        ).grid(row=0, column=1, padx=5, pady=10)

        ctk.CTkButton(
            self, text="▣  Save", command=self.save_callback,
            width=100, **normal
        ).grid(row=0, column=2, padx=5, pady=10)

        ctk.CTkFrame(
            self, width=1, height=28, fg_color="#3A4D65"
        ).grid(row=0, column=3, padx=12, pady=10)

        ctk.CTkLabel(
            self,
            text="Ready  •  NexLang source editor",
            font=("Segoe UI", 11),
            text_color="#91A3B9",
        ).grid(row=0, column=4, sticky="w", padx=8)

        ctk.CTkButton(
            self,
            text="▶  RUN PROGRAM",
            command=self.run_callback,
            width=164,
            height=40,
            corner_radius=9,
            font=("Segoe UI", 12, "bold"),
            fg_color="#138A58",
            hover_color="#0F7048",
            text_color="#FFFFFF",
        ).grid(row=0, column=5, padx=12, pady=9)
