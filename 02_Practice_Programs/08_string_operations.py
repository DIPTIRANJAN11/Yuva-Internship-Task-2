# Program 8: String Operations

print("===== STRING OPERATIONS =====")

text = input("Enter a sentence: ")

print("Original Text:", text)
print("Uppercase:", text.upper())
print("Lowercase:", text.lower())
print("Total Characters:", len(text))
print("Word Count:", len(text.split()))
print("Reversed Text:", text[::-1])

word = input("Enter a word to search: ")

if word.lower() in text.lower():
    print("Word found!")
else:
    print("Word not found!")