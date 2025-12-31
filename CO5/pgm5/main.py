import re
word = input("Enter the word to search: ")

with open("demo.txt", "r") as f:
text = f.read()
pattern = r"\b" + re.escape(word) + r"\b"
matches = re.findall(pattern, text, re.IGNORECASE)
print(f"Occurrences of '{word}':", len(matches))
