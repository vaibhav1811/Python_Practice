# This program reverses the words in a sentence

s = "The sky is blue"  # Original string
# s = "The sky is blue"

l = s.split()  # Split string into list of words
# l = ["The", "sky", "is", "blue"]

l = l[::-1]  # Reverse the list using slicing
# l = ["blue", "is", "sky", "The"]

l = ' '.join(l)  # Join list back into string with space between words
# l = "blue is sky The"

print(l)  # Output: blue is sky The