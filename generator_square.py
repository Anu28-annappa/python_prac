def square_numbers(n):
    for i in range(1, n + 1):
        yield i * i

for square in square_numbers(5):
    print(square)
