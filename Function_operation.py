def calculate(num1, num2, op):
    if op == "+":
        return num1 + num2
    elif op == "-":
        return num1 - num2
    elif op == "*":
        return num1 * num2
    elif op == "/":
        if num2 != 0:
            return num1 / num2
        else:
            return "Division by zero is not allowed"
    else:
        return "Invalid operation"
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Choose operation: ")
print("+")
print("-")
print("*")
print("/")
operation = input("Enter operation:") 
result = calculate(a, b, operation)

print("Result:", result)
