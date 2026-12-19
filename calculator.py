"""
Simple Python Calculator
A beginner-friendly calculator using functions and input validation.
"""

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return None
    return a / b

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")

def main():
    print("===== Python Calculator =====")

    while True:
        print("\nChoose an operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "5":
            print("Thank you for using the calculator!")
            break

        if choice not in {"1", "2", "3", "4"}:
            print("Invalid choice. Please select 1 to 5.")
            continue

        first_number = get_number("Enter the first number: ")
        second_number = get_number("Enter the second number: ")

        if choice == "1":
            result = add(first_number, second_number)
            symbol = "+"
        elif choice == "2":
            result = subtract(first_number, second_number)
            symbol = "-"
        elif choice == "3":
            result = multiply(first_number, second_number)
            symbol = "*"
        else:
            result = divide(first_number, second_number)
            symbol = "/"

        if result is None:
            print("Error: Division by zero is not allowed.")
        else:
            print(f"Result: {first_number:g} {symbol} {second_number:g} = {result:g}")

if __name__ == "__main__":
    main()
