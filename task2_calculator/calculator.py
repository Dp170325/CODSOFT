def calculate(a, b, op):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*" or op == "x" or op == "X":
        return a * b
    if op == "/":
        if b == 0:
            return "ERROR: Division by zero"
        return a / b
    return "ERROR: Unknown operation"

def main():
    print("Simple Calculator")
    try:
        a = float(input("Enter first number: ").strip())
        b = float(input("Enter second number: ").strip())
    except ValueError:
        print("Invalid number entered. Please enter numeric values.")
        return

    op = input("Choose operation (+, -, *, /): ").strip()
    result = calculate(a, b, op)
    print("Result:", result)

if __name__ == "__main__":
    main()
