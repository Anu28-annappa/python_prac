numbers=list(range(1,101))
odd_num=[]
even_num=[]
for num in numbers:
    if num%2==0:
       even_num.append(num)
    else:
        odd_num.append(num)
print("Even numbers:",even_num)
print("Odd numbers:",odd_num)
