
import math


# ==========================================
#           MATHEMATICAL FUNCTIONS
# ==========================================

def addition(a, b):
    return a + b


def subtraction(a, b):
    return a - b


def multiplication(a, b):
    return a * b


def division(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b


def modulus(a, b):
    if b == 0:
        return "Error: Cannot calculate modulus by zero"
    return a % b


def exponentiation(a, b):
    return a ** b


def floor_division(a, b):
    if b == 0:
        return "Error: Cannot floor divide by zero"
    return a // b


def square_root(a):
    if a < 0:
        return "Error: Negative number"
    return math.sqrt(a)


def percentage(a, b):
    return (a * b) / 100


# ==========================================
#             DISPLAY MENU
# ==========================================

def display_menu():

    print("\n" + "=" * 40)
    print("       ADVANCED SMART CALCULATOR")
    print("=" * 40)

    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Exponentiation")
    print("7. Floor Division")
    print("8. Square Root")
    print("9. Percentage")
    print("0. Exit")

    print("=" * 40)


# ==========================================
#          CALCULATION CONTROLLER
# ==========================================

def calculate():

    while True:

        display_menu()

        choice = input("Choose operation (0-9): ")

        if choice == "0":
            print("Thank you for using Smart Calculator!")
            break

        if choice not in ["1", "2", "3", "4", "5",
                          "6", "7", "8", "9"]:

            print("Invalid operation!")
            continue

        try:

            num1 = float(input("Enter first number: "))

            # Square root needs only one number
            if choice == "8":

                result = square_root(num1)

            else:

                num2 = float(input("Enter second number: "))

                if choice == "1":
                    result = addition(num1, num2)

                elif choice == "2":
                    result = subtraction(num1, num2)

                elif choice == "3":
                    result = multiplication(num1, num2)

                elif choice == "4":
                    result = division(num1, num2)

                elif choice == "5":
                    result = modulus(num1, num2)

                elif choice == "6":
                    result = exponentiation(num1, num2)

                elif choice == "7":
                    result = floor_division(num1, num2)

                elif choice == "9":
                    result = percentage(num1, num2)

            print("\nResult:", result)

        except ValueError:
            print("Invalid input! Please enter numbers only.")

        except OverflowError:
            print("Error: The result is too large.")

        except ZeroDivisionError:
            print("Error: Division by zero is not allowed.")

        except Exception as error:
            print("Unexpected error:", error)


# ==========================================
#             MAIN PROGRAM
# ==========================================

if __name__ == "__main__":
    calculate()
