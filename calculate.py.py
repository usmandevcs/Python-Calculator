# PYTHON_CALCULATOR - Enhanced Version

import math

history = []

def calculate(operator, num1, num2):
    """Perform calculation based on operator"""
    if operator == "+":
        return num1 + num2
    elif operator == "-":
        return num1 - num2
    elif operator == "*":
        return num1 * num2
    elif operator == "/":
        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero!")
        return num1 / num2
    elif operator == "//":
        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero!")
        return num1 // num2
    elif operator == "%":
        return num1 % num2
    elif operator == "**":
        return num1 ** num2
    elif operator == "√":
        if num1 < 0:
            raise ValueError("Cannot take square root of negative number!")
        return math.sqrt(num1)
    else:
        raise ValueError(f"Invalid operator: {operator}")

def show_menu():
    print("\n" + "="*40)
    print("CALCULATOR MENU")
    print("="*40)
    print("Basic: +, -, *, /, %, //, **")
    print("Special: √ (square root)")
    print("Other: h (history), c (clear), q (quit)")
    print("="*40)

def show_history():
    if history:
        print("\n--- Calculation History ---")
        for i, calc in enumerate(history, 1):
            print(f"{i}. {calc}")
    else:
        print("No history yet!")

# Main loop
print("Welcome to Python Calculator!")
show_menu()

while True:
    try:
        operator = input("\nEnter operator (or h/c/q): ").strip()
        
        if operator.lower() == 'q':
            print("Thank you for using Calculator! Goodbye!")
            break
        elif operator.lower() == 'h':
            show_history()
            continue
        elif operator.lower() == 'c':
            history.clear()
            print("History cleared!")
            continue
        elif operator == '√':
            num1 = float(input("Enter number: "))
            result = calculate(operator, num1, 0)
        elif operator in ['+', '-', '*', '/', '//', '%', '**']:
            num1 = float(input("Enter 1st number: "))
            num2 = float(input("Enter 2nd number: "))
            result = calculate(operator, num1, num2)
        else:
            print("Invalid operator! Use: +, -, *, /, %, //, **, √, h, c, q")
            continue
        
        result = round(result, 3)
        print(f"Result: {result}")
        history.append(f"{num1} {operator} {num2 if operator != '√' else ''} = {result}")
        
    except ValueError as e:
        print(f"Error: {e}")
    except ZeroDivisionError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

