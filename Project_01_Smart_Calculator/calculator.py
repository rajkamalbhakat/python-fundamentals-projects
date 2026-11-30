import math
print("================================")
print("     Advanced Calculator")
print("================================")


while True:

    try:
        num1 = float(input("\nEnter first number:"))
        num2 = float(input("Enter second number:"))
    except ValueError:
        print("Invalid input! Enter numeric values only.")
        continue  

    print("\nAvailable operations")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. modulus")
    print("6. Exponentiation")
    print("7. Floor Division")
    print("8. Square Root")
    print("9. percentage")


    choice = input("Choose an operation (1-9):")

    print("\nFirst number:", num1)
    print("Second number:", num2)
    print("Selected operation:", choice)


    if choice == "1":
        result = num1 + num2

    elif choice == "2":
        result = num1 - num2

    elif choice == "3":
        result = num1 * num2

    elif choice == "4":
        if num2 !=0:
            result = num1 / num2
        else:
            result = "Error: Division by zero is not allowed."
    elif choice == "5":
        if num2 != 0:
            result = num1 % num2
        else:
            result = "Error: Division by zero is not allowed."

    elif choice == "6":
        result = num1 ** num2

    elif choice == "7":
        if num2 != 0:
            result = num1 // num2
        else:
            result = "Error: Division by zero is not allowed."

    elif choice == "8":
        if num1 >=0:
            result = math.sqrt(num1)
        else:
            result = "Error: Square root of negative number is not allowed."

    elif choice == "9":
        result = (num1 / num2) * 100

    print("\nResult:", result)

    again = input("\nDo you want to perform another calculation? (yes/no):")
    if again.lower() != "yes":
        print("Thank you for using the calculator. Goodbye!")
        break