logo = """
 _____________________
|  _________________  |
| |              0. | |
| |_________________| |
|  ___ ___ ___   ___  |
| | 7 | 8 | 9 | | + | |
| |___|___|___| |___| |
| | 4 | 5 | 6 | | - | |
| |___|___|___| |___| |
| | 1 | 2 | 3 | | x | |
| |___|___|___| |___| |
| | . | 0 | = | | / | |
| |___|___|___| |___| |
|_____________________|
"""
print(logo)

def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def division(n1, n2):
    return n1 / n2

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": division
}

def calculator():
    first_number = float(input("What's the first number?: "))

    should_continue = True

    while should_continue:
        for symbol in operations:
            print(symbol)

        operator = input("Pick an operation: ")
        if operator not in operations:
            print("Invalid operator. Try again.")
            continue

        next_number = float(input("What's the next number?: "))
        calculation_function = operations[operator]
        result = calculation_function(first_number, next_number)

        print(f"{first_number} {operator} {next_number} = {result}")

        cont = input(f"Type 'y' to continue calculating with {result}, or 'n' to start a new calculation: ").lower()

        if cont == "y":
            first_number = result
        else:
            should_continue = False
            calculator()  

calculator()
