def restrict_division_by_zero(func):
    def wrapper(a, b):
        if b == 0:
            print("Error: Division by zero is not allowed")
            return None
        return func(a, b)
    return wrapper

@restrict_division_by_zero
def divide(a, b):
    return a / b

print(divide(10, 2))
print(divide(10, 0))
