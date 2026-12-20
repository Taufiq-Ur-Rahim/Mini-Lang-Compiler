
import re


class CodeGenerator:

    def __init__(self):
        self.generated_code = []

    def generate(self, tac_code):

        self.generated_code = []

        for instruction in tac_code:

            instruction = instruction.strip()

            if not instruction:
                continue

            if instruction.startswith("PRINT "):

                expression = instruction[6:].strip()
                expression = self.convert_operators(expression)

                self.generated_code.append(
                    f"print({expression})"
                )

            else:

                instruction = self.convert_operators(instruction)
                self.generated_code.append(instruction)

        return "\n".join(self.generated_code)

    def convert_operators(self, expression):

        expression = re.sub(r"\bAND\b", "and", expression)
        expression = re.sub(r"\bOR\b", "or", expression)
        expression = re.sub(r"\bNOT\b", "not", expression)

        # Add a space after NOT when followed by an operand.
        expression = re.sub(r"\bnot(?=\w)", "not ", expression)

        return expression

    def display(self):

        print("\n========== GENERATED PYTHON CODE ==========")

        print("\n".join(self.generated_code))

        print("============================================")
