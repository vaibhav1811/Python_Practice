# Write a Python program that takes a string 
# and a count as input and prints all the words 
# in the string that appear at least the specified 
# number of times.
str1 = input("Enter a string: ")
n = int(input("Enter a Count: "))
str1=str1.split()
counts=dict()

for word in str1:
    if word in counts:
        counts[word] += 1
    else:        
        counts[word] = 1

word_list=[]
for key in counts:
    if counts[key] >= n:
        word_list.append(key)
if len(word_list) > 0:
    print("Words that appear at least", n, "times:", word_list)
else:
    print("Na")