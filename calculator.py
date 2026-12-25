
print("===== MY CALCULATOR =====")

while True:

    try:
        num1 = float(input("\nEnter first number: "))
        num2 = float(input("Enter second number: "))

    except ValueError:
        print("Error! Please enter valid numbers.")
        continue

    operator = input("Choose operation (+, -, *, /): ")

    if operator == "+":
        print("Result:", num1 + num2)

    elif operator == "-":
        print("Result:", num1 - num2)

    elif operator == "*":
        print("Result:", num1 * num2)

    elif operator == "/":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Cannot divide by zero!")

    else:
        print("Invalid operator!")

    choice = input("\nCalculate again? (yes/no): ")

    if choice.lower() != "yes":
        print("Thank you for using calculator!")
        break
