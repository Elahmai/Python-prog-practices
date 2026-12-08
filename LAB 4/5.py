
# Enter a paragraph
paragraph = input("Enter a paragraph: ")

# Convert text to lowercase and split it into words
words = paragraph.lower().split()

# Dictionary to store word frequencies
frequency = {}

# Count each word
for word in words:
    word = word.strip(".,!?;:")

    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

# Display total number of words
print("\nTotal number of words:", sum(frequency.values()))

# Display unique words
print("Number of unique words:", len(frequency))

# Display frequency of each word
print("\nWord frequencies:")
for word, count in frequency.items():
    print(word, ":", count)

# Find the most frequent word
most_word = max(frequency, key=frequency.get)
print("\nMost frequent word:", most_word)

# Find the least frequent word
least_word = min(frequency, key=frequency.get)
print("Least frequent word:", least_word)

# Display words occurring more than five times
print("\nWords occurring more than five times:")
for word, count in frequency.items():
    if count > 5:
        print(word, ":", count)

# Search for a particular word
search_word = input("\nEnter a word to search: ").lower()

if search_word in frequency:
    print(search_word, "appears", frequency[search_word], "times.")
else:
    print("Word not found.")
