def add(x, y):
    return x + y

def sub(x, y):
    return x - y

def mul(x, y):
    return x * y

def div(x, y):
    if y == 0:
        return "Error: Division by zero"
    return x / y

def calculator():
    operations = {
        '+': add,
        '-': sub,
        '*': mul,
        '/': div
    }

    while True:
        operation = input("Choose operation (+, -, *, /) or 'exit' to quit: ")
        if operation == 'exit':
            print("Exited!")
            break

        if operation not in operations:
            print("Invalid operation. Try again.")
            continue

        x = int(input("Enter first number: "))
        y = int(input("Enter second number: "))
        result = operations[operation](x, y)
        print(f"Result: {result}")

calculator()