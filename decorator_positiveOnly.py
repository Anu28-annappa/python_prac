def positive_num(func):
    def wrapper(num):
        if num>0:
            return func(num)
        else:
            return "only positive numbers allowed"
    return wrapper
@positive_num
def square(n):
   return n*n
print(square(5))

        
