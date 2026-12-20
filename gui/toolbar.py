
import customtkinter as ctk


class ToolBar(ctk.CTkFrame):

    def __init__(
        self,
        master,
        new_callback,
        open_callback,
        save_callback,
        run_callback,
        **kwargs
    ):
        super().__init__(master, **kwargs)

        self.new_callback = new_callback
        self.open_callback = open_callback
        self.save_callback = save_callback
        self.run_callback = run_callback

        self.grid_columnconfigure(4, weight=1)

        button_style = {
            "height": 36,
            "corner_radius": 8,
            "font": ("Arial", 12, "bold"),
            "fg_color": "#29384D",
            "hover_color": "#3B506B",
            "text_color": "#E5EAF3"
        }

        ctk.CTkButton(
            self,
            text="＋  New",
            command=self.new_callback,
            width=95,
            **button_style
        ).grid(row=0, column=0, padx=(12, 5), pady=10)

        ctk.CTkButton(
            self,
            text="📂  Open",
            command=self.open_callback,
            width=100,
            **button_style
        ).grid(row=0, column=1, padx=5, pady=10)

        ctk.CTkButton(
            self,
            text="💾  Save",
            command=self.save_callback,
            width=100,
            **button_style
        ).grid(row=0, column=2, padx=5, pady=10)

        ctk.CTkFrame(
            self,
            width=1,
            height=25,
            fg_color="#40516A"
        ).grid(row=0, column=3, padx=12, pady=10)

        ctk.CTkLabel(
            self,
            text="Ready to compile your NexLang program?",
            font=("Arial", 11),
            text_color="#94A3B8"
        ).grid(row=0, column=4, sticky="w", padx=8)

        ctk.CTkButton(
            self,
            text="▶  RUN PROGRAM",
            command=self.run_callback,
            width=155,
            height=38,
            corner_radius=9,
            font=("Arial", 12, "bold"),
            fg_color="#15803D",
            hover_color="#166534",
            text_color="#FFFFFF"
        ).grid(row=0, column=5, padx=12, pady=9)
