def call_once(func):
    has_been_called = False

    def wrapper(*args, **kwargs):
        nonlocal has_been_called
        if has_been_called:
            print("This function can only be called once")
            return None
        has_been_called = True
        return func(*args, **kwargs)
    return wrapper

@call_once
def greet():
    print("Hello!")

greet()
greet()
