PLUGIN_INFO = {
    "name": "Calculator",
    "version": "1.0",
    "author": "you",
    "description": "Does basic math operations",
}


def run():
    print("\nCalculator Plugin")
    print("Operations: + - * /")

    try:
        a = float(input("First number: "))
        op = input("Operation (+ - * /): ").strip()
        b = float(input("Second number: "))
    except ValueError:
        print("Please enter valid numbers.")
        return

    if op == "+":
        result = a + b
    elif op == "-":
        result = a - b
    elif op == "*":
        result = a * b
    elif op == "/":
        if b == 0:
            print("Can't divide by zero.")
            return
        result = a / b
    else:
        print("Unknown operation.")
        return

    print(f"Result: {result}")