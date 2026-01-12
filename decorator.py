def my_decorator(func):
    def wrapper():
        print("Before the function runs")
        func()
        print("After the function runs")
    return wrapper
   # Using the decorator:
@my_decorator
def say_hello():
    print("Hell,buddy!")
say_hello()
