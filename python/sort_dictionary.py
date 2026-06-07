# Approach 1: Sort by KEYS
# Steps: 1) Extract keys using dict1.keys() → [575, 456, 142, 379]
#        2) Sort keys numerically → [142, 379, 456, 575]
#        3) Build new dict by iterating sorted keys
dict1={575:"apple",456:"guava",142:"banana",379:"cherry"}

d=sorted(dict1.keys())
dict2={}

for i in d:
 dict2[i]=dict1[i]

print(dict2)
# Output: {142: 'banana', 379: 'cherry', 456: 'guava', 575: 'apple'}
# Keys ordered numerically: 142 → 379 → 456 → 575


# Approach 2: Sort by VALUES, using dict comprehension
# Steps: 1) Use dict3.items() to get (key, value) pairs
#        2) sorted(..., key=lambda x:x[1]) sorts by VALUE (x[1] = fruit name)
#        3) Build new dict using comprehension: {key:value for key,value in ...}
# Sorting by value alphabetically: apple → banana → cherry → guava
dict3={575:"apple",456:"guava",142:"banana",379:"cherry"}

dict4={key:value for key,value in sorted(dict3.items(),key=lambda x:x[1])}

print(dict4)
# Output: {575: 'apple', 142: 'banana', 379: 'cherry', 456: 'guava'}
# Keys ordered by fruit name (alphabetically): 575 → 142 → 379 → 456