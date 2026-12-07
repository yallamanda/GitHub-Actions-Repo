"""A simple calculator module."""

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


if __name__ == "__main__":
    print("Python Calculator")
    print("Choose: +, -, *, /")
    try:
        first = float(input("Enter first number: "))
        operator = input("Enter operator (+, -, *, /): ").strip()
        second = float(input("Enter second number: "))

        operations = {
            "+": add,
            "-": subtract,
            "*": multiply,
            "/": divide,
        }
        if operator not in operations:
            print("Invalid operator")
        else:
            print("Result:", operations[operator](first, second))
    except ValueError as error:
        print("Error:", error)
