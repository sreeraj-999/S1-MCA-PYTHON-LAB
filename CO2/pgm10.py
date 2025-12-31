nums = list(map(int, input("Enter integers separated by space: ").split()))
positive = [x for x in nums if x > 0]
print("Positive numbers:", positive)
n = int(input("\nEnter N: "))
squares = [i ** 2 for i in range(1, n + 1)]
print("Squares of first", n, "numbers:", squares)
word = input("\nEnter a word: ")
vowels = [ch for ch in word if ch.lower() in 'aeiou']
print("Vowels in the word:", vowels)
ordinals = [ord(ch) for ch in word]
print("Ordinal values of each character:", ordinals)
