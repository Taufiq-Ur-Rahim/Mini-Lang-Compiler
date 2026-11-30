
class Executor:

    def __init__(self):
        self.output = []

    def execute(self, generated_code):

        self.output = []

        # Capture print output
        def custom_print(*args, **kwargs):
            self.output.append(
                " ".join(str(arg) for arg in args)
            )

        execution_environment = {
            "__builtins__": {
                "print": custom_print
            }
        }

        try:
            exec(
                generated_code,
                execution_environment
            )

            return self.output

        except Exception as error:
            raise RuntimeError(
                f"Execution Error: {error}"
            )

    def display(self):

        print("\n========== PROGRAM OUTPUT ==========")

        for line in self.output:
            print(line)

        print("====================================")
