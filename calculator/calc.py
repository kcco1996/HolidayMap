# Number entry

num1 = float(input("Enter first number"))
num2 = float(input("Enter second number"))

operation = input("Enter operation (+, -, *, /): ")

# Performing the calculation

if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Error cannot divide by zero!"

else:
    result = "Invalid operation"

# Show the result

print("Result:", result)