# maximum and minimum repeated character in a string 
# without having an O(n^2) time complexity

s = "itiinhinnyttt"
ch={}

for i in s:
 if i in ch:
  ch[i] += 1
 else:
  ch[i] = 1


max_char=max(ch,key = ch.get)
min_char=min(ch,key = ch.get)
print(max_char)
print(min_char)