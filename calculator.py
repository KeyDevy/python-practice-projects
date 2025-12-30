print("Tip: Press q anytime to quit.")

print("=== Simple Calculator ===")

while True:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    print("Choose an operation:")
    print("1 = Add")
    print("2 = Subtract")
    print("3 = Multiply")
    print("4 = Divide")
    print("q = Quit")

    choice = input("Enter your choice: ")

    if choice == "q":
        print("Goodbye.")
        break

    if choice == "1":
        result = num1 + num2
    elif choice == "2":
        result = num1 - num2
    elif choice == "3":
        result = num1 * num2
    elif choice == "4":
        if num2 == 0:
            result = "Cannot divide by zero."
        else:
            result = num1 / num2
    else:
        print("Invalid choice.")
        continue

    print("Result:", result)
