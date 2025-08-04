#!/usr/bin/env python3
"""
Calculator CLI App
A command-line calculator supporting basic mathematical operations.
Created for Python Developer Internship Task 1.
"""

def add(x, y):
    """Addition operation"""
    return x + y

def subtract(x, y):
    """Subtraction operation"""
    return x - y

def multiply(x, y):
    """Multiplication operation"""
    return x * y

def divide(x, y):
    """Division operation with zero division handling"""
    if y == 0:
        return "Error: Cannot divide by zero!"
    return x / y

def get_number(prompt):
    """Get a valid number from user input"""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Error: Please enter a valid number!")

def display_menu():
    """Display the calculator menu"""
    print("\n" + "="*40)
    print("         CALCULATOR CLI APP")
    print("="*40)
    print("Select operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exit")
    print("-"*40)

def get_operation_choice():
    """Get valid operation choice from user"""
    while True:
        try:
            choice = int(input("Enter choice (1-5): "))
            if choice in [1, 2, 3, 4, 5]:
                return choice
            else:
                print("Error: Please enter a number between 1 and 5!")
        except ValueError:
            print("Error: Please enter a valid number!")

def perform_calculation(choice, num1, num2):
    """Perform calculation based on user choice"""
    operations = {
        1: (add, "+"),
        2: (subtract, "-"),
        3: (multiply, "*"),
        4: (divide, "/")
    }
    
    if choice in operations:
        func, symbol = operations[choice]
        result = func(num1, num2)
        
        if isinstance(result, str):  # Error message
            print(f"\n{result}")
        else:
            print(f"\nResult: {num1} {symbol} {num2} = {result}")
    
def main():
    """Main calculator function"""
    print("Welcome to Calculator CLI App!")
    print("Perform basic mathematical operations with ease.")
    
    while True:
        display_menu()
        choice = get_operation_choice()
        
        if choice == 5:
            print("\nThank you for using Calculator CLI App!")
            print("Goodbye! 👋")
            break
        
        # Get numbers from user
        print(f"\nYou selected operation {choice}")
        num1 = get_number("Enter first number: ")
        num2 = get_number("Enter second number: ")
        
        # Perform calculation
        perform_calculation(choice, num1, num2)
        
        # Ask if user wants to continue
        while True:
            continue_calc = input("\nDo you want to perform another calculation? (y/n): ").lower()
            if continue_calc in ['y', 'yes']:
                break
            elif continue_calc in ['n', 'no']:
                print("\nThank you for using Calculator CLI App!")
                print("Goodbye! 👋")
                return
            else:
                print("Please enter 'y' for yes or 'n' for no.")

if __name__ == "__main__":
    main()
