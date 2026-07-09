def calculator():
    print("Simple Python Calculator")
    print("Operations: +  -  *  /  ** (power)  % (modulus)")
    print("Type 'q' to quit\n")

    while True:
        num1_input = input("Enter first number (or 'q' to quit): ")
        if num1_input.lower() == 'q':
            break

        op = input("Enter operation (+, -, *, /, **, %): ")

        num2_input = input("Enter second number: ")

        try:
            num1 = float(num1_input)
            num2 = float(num2_input)
        except ValueError:
            print("Error: Please enter valid numbers.\n")
            continue

        if op == '+':
            result = num1 + num2
        elif op == '-':
            result = num1 - num2
        elif op == '*':
            result = num1 * num2
        elif op == '/':
            if num2 == 0:
                print("Error: Cannot divide by zero.\n")
                continue
            result = num1 / num2
        elif op == '**':
            result = num1 ** num2
        elif op == '%':
            if num2 == 0:
                print("Error: Cannot divide by zero.\n")
                continue
            result = num1 % num2
        else:
            print("Error: Unknown operation.\n")
            continue

        # Show as int if it's a whole number
        if result == int(result):
            result = int(result)

        print(f"Result: {num1} {op} {num2} = {result}\n")

    print("Goodbye!")


if __name__ == "__main__":
    calculator()