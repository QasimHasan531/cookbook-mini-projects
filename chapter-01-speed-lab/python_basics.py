"""The Python refresher from "Introducing Python", as one runnable script."""
import os
import random
import tempfile
from random import randint


def help_functions():
    # In the interactive interpreter, help(0) shows the full documentation.
    print(int.__doc__.splitlines()[0])
    print(dir(float)[:5])
    print(abs.__doc__)
    print(int("0b100", base=0))


def assignments_and_data_types():
    variable = 3
    variable += 2
    variable -= 1
    print(variable)

    text = "Hello"
    text += " Parallel Programming CookBook Second Edition!"
    print(text)

    list_1 = [1, ["item_1", "item_1"], ("a", "tuple")]  # lists can be nested
    list_2 = ["item_1", -10000, 5.01]
    print(list_1[2], list_1[1][0], list_2[0], list_2[-1])  # -1 is the last item

    dictionary = {"Key 1": "item A", "Key 2": "item B", 3: 1000}
    print(dictionary["Key 1"], dictionary["Key 2"], dictionary[3])

    list_3 = ["Hello", "Ruvika", "how", "are", "you?"]
    print(list_3[0:1], list_3[2:6])  # slicing: start is included, end is not


def strings():
    print("she loves ' giancarlo")
    print("""I am a
multi-line
string""")
    print("My name is %s !" % "Mr. Wolf")


def flow_control():
    num = 1
    if num > 0:
        print("Positive number")
    elif num == 0:
        print("Zero")
    else:
        print("Negative number")

    total = 0
    for value in [6, 6, 3, 8, -3, 2, 5, 44, 12]:
        total = total + value
    print("The sum is", total)

    n, total, i = 10, 0, 1
    while i <= n:
        total = total + i
        i = i + 1
    print("The sum is", total)


def functions():
    def my_function(x, y=10):  # y has a default value
        return x * 5 + 2 * y

    print(my_function(1), my_function(1, 100))

    for city in ["Napoli", "Mumbai", "Amsterdam"]:
        print(city)

    function_var = lambda x: x * 5  # a small, single-line function
    print(function_var(10))


class FirstClass:
    common_value = 10

    def __init__(self):
        self.my_value = 100

    def my_func(self, arg1, arg2):
        return self.my_value * arg1 * arg2


class SecondClass(FirstClass):  # inherits my_func and common_value
    def __init__(self, arg1):
        self.my_value = 764
        print(arg1)


def classes():
    first, second = FirstClass(), FirstClass()
    print(first.my_func(1, 2))
    first.common_value = 1500  # changes this instance only
    print(first.common_value, second.common_value)
    print(SecondClass("hello PACKT!!!!").my_func(1, 2))


def exceptions():
    try:
        10 / 0
    except ZeroDivisionError:
        print("Oops, error.")
    finally:
        print("We finished.")  # runs whether or not there was an error


def imports_and_files():
    print(random.randint(1, 101), randint(1, 102))

    # A temporary folder, so that the example leaves no file behind.
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "test.txt")
        with open(path, "w") as f:  # "with" closes the file for us
            f.write("first line of file\n")
            f.write("second line of file\n")
        with open(path) as f:
            print(f.read(), end="")


def list_comprehensions():
    print([x for x in "python"])
    print([x * 10 for x in range(1, 11)])


if __name__ == "__main__":
    for section in (help_functions, assignments_and_data_types, strings,
                    flow_control, functions, classes, exceptions,
                    imports_and_files, list_comprehensions):
        print(f"\n--- {section.__name__} ---")
        section()
