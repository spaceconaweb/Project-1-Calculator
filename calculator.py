"""
Simple Calculator
Author: Your Name
Description: A beginner-friendly calculator that performs
basic arithmetic operations.
"""

# This function adds two numbers
def add(number1, number2):
    return number1 + number2


# This function subtracts two numbers
def subtract(number1, number2):
    return number1 - number2


# This function multiplies two numbers
def multiply(number1, number2):
    return number1 * number2


# This function divides two numbers
def divide(number1, number2):
    # We must check if number2 is zero
    # Because division by zero is not allowed
    if number2 == 0:
        return "Error: Cannot divide by zero!"
    return number1 / number2


# This function shows the menu to the user
def show_menu():
    print("\n--- Simple Calculator ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")


# This is the main program
def main():
    while True:  # This makes the program keep running
        show_menu()

        choice = input("Choose an option (1-5): ")

        # If user wants to exit
        if choice == "5":
            print("Thank you for using the calculator. Goodbye!")
            break

        # Ask user for numbers
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input! Please enter numbers only.")
            continue

        # Perform calculation based on user choice
        if choice == "1":
            print("Result:", add(num1, num2))
        elif choice == "2":
            print("Result:", subtract(num1, num2))
        elif choice == "3":
            print("Result:", multiply(num1, num2))
        elif choice == "4":
            print("Result:", divide(num1, num2))
        else:
            print("Invalid choice! Please select between 1-5.")


# This ensures the program runs only if this file is executed
if __name__ == "__main__":
    main()