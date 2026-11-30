
import customtkinter as ctk


class ToolBar(ctk.CTkFrame):
    def __init__(self, master, new_callback, open_callback,
                 save_callback, run_callback, **kwargs):

        super().__init__(master, **kwargs)

        self.new_callback = new_callback
        self.open_callback = open_callback
        self.save_callback = save_callback
        self.run_callback = run_callback

        ctk.CTkLabel(
            self,
            text="NexLang IDE",
            font=("Arial", 20, "bold"),
            text_color="#61afef"
        ).pack(side="left", padx=20, pady=10)

        buttons = [
            ("New", self.new_callback),
            ("Open", self.open_callback),
            ("Save", self.save_callback),
            ("▶ Run", self.run_callback)
        ]

        for name, callback in buttons:
            color = "#238636" if name == "▶ Run" else "#343b49"

            ctk.CTkButton(
                self,
                text=name,
                command=callback,
                width=85,
                fg_color=color,
                hover_color="#505968"
            ).pack(side="left", padx=5, pady=10)
