
class CodeGenerator:

    def __init__(self):
        self.generated_code = []

    def generate(self, instructions):

        self.generated_code = []

        for instruction in instructions:

            instruction = instruction.strip()

            if not instruction:
                continue

            # Convert PRINT to Python print()
            if instruction.startswith("PRINT "):

                expression = instruction[6:].strip()

                self.generated_code.append(
                    f"print({expression})"
                )

            # Convert assignment instructions
            elif "=" in instruction:

                self.generated_code.append(
                    instruction
                )

            else:
                raise Exception(
                    f"Invalid TAC instruction: {instruction}"
                )

        return "\n".join(self.generated_code)

    def display(self):

        print("\n========== GENERATED PYTHON CODE ==========")

        print("\n".join(self.generated_code))

        print("============================================")
