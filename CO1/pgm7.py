import math
l = [i for i in input("Enter List: ").split(',')]
print("Number of elements:", len(l))
count = 0
for i in l:
    count += i.lower().count('a')
print("Count of Letter 'A':", count)
