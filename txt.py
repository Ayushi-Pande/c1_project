message = input("Enter the message")

#1. Convert the message to lowercase
message = message.lower()

#2. Split the message into individual words
words = message.split()

#3. Unique words
unique_words =set(words)

print("Lowercase message:", message)
print("Individual words:", words)
print("Unique words:", unique_words)

# 4. Check whether a specific word is present
word = input("Enter the word to search: ").lower()

if word in words:
    print("The word is present in the message.")
else:
    print("The word is not present in the message.")