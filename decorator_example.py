def outer_function(msg):   # Outer function
  def inner_function():  # Inner function
     print("Message:", msg)
  return inner_function # Returning inner function, not calling it
#Now let’s use it:
my_closure = outer_function("Hello Python")
my_closure()   # Output: Message: Hello Python
