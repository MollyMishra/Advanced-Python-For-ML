
def show_output(operation):

    def decorate(func):

        def execute(a, b):

            result = func(a, b)

            print("\n----------------------")
            print("Selected Operation:", operation)
            print("Number 1:", a)
            print("Number 2:", b)
            print("Final Answer:", result)
            print("----------------------")

            return result

        return execute

    return decorate


@show_output("Addition")
def add_numbers(x, y):
    return x + y


add_numbers(9, 9)
