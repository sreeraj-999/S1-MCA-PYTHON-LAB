string = input("Enter a string: ")
freq = {}

for ch in string:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1

print("Character Frequency:")
for k, v in freq.items():
    print(k, ":", v)
