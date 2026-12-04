while True:
    print("=== Calculator Menu ===")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("0. Exit")
    choice = input("Enter your choice: ")

    if choice == "0":
        print("Goodbye!")
        break
    elif choice in ("1", "2", "3", "4"):
        a = float(input("First number: "))
        b = float(input("Second number: "))
        if choice == "1":
            print("Result:", a + b)
        elif choice == "2":
            print("Result:", a - b)
        elif choice == "3":
            print("Result:", a * b)
        elif b == 0:
            print("Cannot divide by zero.")
        else:
            print("Result:", a / b)
    else:
        print("Unknown option. Choose 0-4.")
