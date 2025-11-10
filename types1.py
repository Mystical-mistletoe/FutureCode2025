numbers = input().split()

summ = 0
for i in numbers:
    summ += int(i)

print(summ / len(numbers))
