
# simple_calculator.py

# Ask the user to enter two numbers
try:
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))

    # Ask the user to choose an operation
    operation = input("Choose an operation (+, -, *, /): ")

    # Perform the selected calculation
    if operation == "+":
        result = num1 + num2
    elif operation == "-":
        result = num1 - num2
    elif operation == "*":
        result = num1 * num2
    elif operation == "/":
        if num2 != 0:
            result = num1 / num2
        else:
            print("Error: Cannot divide by zero.")
            result = None
    else:
        print("Error: Unsupported operation.")
        result = None

    # Display the result
    if result is not None:
        print(f"{num1:g} {operation} {num2:g} = {result:g}")

except ValueError:
    print("Error: Please enter valid numeric values.")
