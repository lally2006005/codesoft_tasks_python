def calculate(num1, num2, operator):
    """Performs basic arithmetic operations."""
    if operator == "+":
        return num1 + num2
    elif operator == "-":
        return num1 - num2
    elif operator == "*":
        return num1 * num2
    elif operator == "/":
        if num2 == 0:
            return "Error: Division by zero is not allowed."
        return num1 / num2
    else:
        return "Error: Invalid operator."


def main():
    print("=== Simple Calculator ===")
    
    try:
        # Take user input
        num1 = float(input("Enter first number: "))
        operator = input("Enter operation (+, -, *, /): ")
        num2 = float(input("Enter second number: "))

        # Perform calculation
        result = calculate(num1, num2, operator)

        # Display result
        print("Result:", result)

    except ValueError:
        print("Error: Please enter valid numeric values.")


if __name__ == "__main__":
    main()