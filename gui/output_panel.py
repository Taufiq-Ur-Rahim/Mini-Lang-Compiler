
import customtkinter as ctk


class OutputPanel(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.tabs = ctk.CTkTabview(self)
        self.tabs.pack(fill="both", expand=True, padx=5, pady=5)

        self.tabs.add("Output")
        self.tabs.add("Errors")
        self.tabs.add("Compiler Log")

        self.output = self.create_textbox("Output")
        self.errors = self.create_textbox("Errors")
        self.logs = self.create_textbox("Compiler Log")

    def create_textbox(self, tab):
        textbox = ctk.CTkTextbox(
            self.tabs.tab(tab),
            font=("Consolas", 13),
            wrap="word"
        )
        textbox.pack(fill="both", expand=True)
        return textbox

    def write(self, textbox, message):
        textbox.configure(state="normal")
        textbox.delete("1.0", "end")
        textbox.insert("1.0", str(message))
        textbox.configure(state="disabled")

    def show_output(self, message):
        self.write(self.output, message)

    def show_errors(self, message):
        self.write(self.errors, message)

    def show_logs(self, message):
        self.write(self.logs, message)

    def clear(self):
        self.show_output("")
        self.show_errors("")
        self.show_logs("")
