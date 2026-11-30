
import customtkinter as ctk


class TACViewer(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.text = ctk.CTkTextbox(
            self,
            font=("Consolas", 13),
            wrap="none"
        )

        self.text.pack(fill="both", expand=True, padx=5, pady=5)

    def update_tac(self, instructions):
        self.text.configure(state="normal")
        self.text.delete("1.0", "end")

        for instruction in instructions:
            self.text.insert("end", str(instruction) + "\n")

        self.text.configure(state="disabled")
