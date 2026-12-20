
class ProgramExecutor:

    def __init__(self):
        self.output = []

    def execute(self, python_code):

        self.output = []

        def custom_print(*args, **kwargs):
            text = " ".join(str(arg) for arg in args)
            self.output.append(text)

        try:
            exec(
                python_code,
                {
                    "__builtins__": {
                        "print": custom_print
                    }
                }
            )

            return self.output

        except Exception as error:
            raise Exception(f"Execution Error: {error}")

    def get_output(self):
        return self.output
