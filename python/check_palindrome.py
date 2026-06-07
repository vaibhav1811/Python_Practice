# s = "nitins"

# if s == s[::-1]:
#  print("Yes, it is a palindrome")
# else:
#  print("Not a palindrome")


#alternative way

s = "nitinb"
n= len(s)
x = 0

for i in range(n):
 if s[i] != s[n-i-1]:
  x = 1
  break

if x == 0:
 print("Yes ,palindrome")
else:
 print("No,not a palindrome")