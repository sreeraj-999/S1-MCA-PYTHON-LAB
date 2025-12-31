nums = [int(x) for x in input("Enter numbers: ").split()]
result = ['over' if n > 100 else n for n in nums]
print(result)
