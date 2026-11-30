
class SymbolTable:

    def __init__(self):
        self.symbols = {}

    # Add a new variable
    def declare(self, name, value=None):

        if name in self.symbols:
            raise Exception(
                f"Semantic Error: Variable '{name}' "
                f"is already declared."
            )

        self.symbols[name] = value

    # Check whether variable exists
    def exists(self, name):
        return name in self.symbols

    # Get variable value
    def lookup(self, name):

        if name not in self.symbols:
            raise Exception(
                f"Semantic Error: Variable '{name}' "
                f"is not declared."
            )

        return self.symbols[name]

    # Update variable value
    def update(self, name, value):

        if name not in self.symbols:
            raise Exception(
                f"Semantic Error: Variable '{name}' "
                f"is not declared."
            )

        self.symbols[name] = value

    # Display all declared variables
    def display(self):

        print("\n========== SYMBOL TABLE ==========")

        if not self.symbols:
            print("No variables declared.")

        else:
            for name, value in self.symbols.items():
                print(f"Name: {name} | Value: {value}")

        print("==================================")
