

def get_stats(numbers):
    total = 0
    highest = numbers[0]
    for num in numbers:
        total = total + num;
        average = total / len(numbers)



        if num > highest:
            highest = num
    return total, average, highest



myList=[10, 25, 3, 47, 18]
a, b, c = get_stats(myList)

print(a, b, c)