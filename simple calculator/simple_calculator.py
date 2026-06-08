try:
    a = int(input("Enter the first number: "))
    b = int(input("Enter the second number: "))
    operation = input("Enter the operation (+, -, *, /): ")
    match operation:
        case "+":
            result = a + b
        case "-":
            result = a - b
        case "*":
            result = a * b
        case "/":
            if b != 0:
                result = a / b
            else:
                print("Error: Division by zero is not allowed.")
                exit()
    print(f"Result: {result}")

except Exception as e:
    print("enter a valid value")