
print("Welcome to Word Counter!")

text = input("Enter your sentence: ")

words = text.split()

word_count = len(words)

print("Total words:", word_count)
