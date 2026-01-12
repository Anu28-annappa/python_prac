numbers = [1, 2, 2, 3, 4, 4, 4, 5,6,9]
count_dict = {}
for num in numbers:
    count_dict[num] = numbers.count(num)
print(count_dict)
