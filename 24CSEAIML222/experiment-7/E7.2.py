#wap to create string which contain a paragraph now find
#i) count how many word it contains
#ii) how many palindrome exist
#iii) print each word in reverse order

paragraph = """This is a sample paragraph. It contains several words, some of which might be palindromes like radar or level. Palindromes read the same forwards and backwards. 
Let's count the words and find palindromes."""

import string

paragraph = "Madam, I refer to the civic level radar!"

# Cleaning and splitting
words = paragraph.translate(str.maketrans('', '', string.punctuation)).split()
words = [word.lower() for word in words]

# i) Count total words
word_count = len(words)
print(f"Total number of words: {word_count}")

# ii) Count palindromes (adding a length check for better accuracy)
palindromes = [word for word in words if len(word) > 1 and word == word[::-1]]
print(f"Number of palindromes: {len(palindromes)} ({', '.join(palindromes)})")

# iii) Print each word in reverse order
reversed_words = [word[::-1] for word in words]
print(f"Words reversed: {reversed_words}")
