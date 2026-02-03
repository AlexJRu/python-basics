# 1. Ask for the numbers
num1 = float(input("First number: "))
num2 = float(input("Second number: "))

# 2. Ask for the operation
operation = input("Operation (+, -, *, /): ")

# 3. Perform the operation based on user's choice
if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    result = num1 / num2
else:
    print("Invalid operation")
    result = "N/A"

# 4. Show the result
print(f"Result: {result}")