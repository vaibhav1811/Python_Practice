# finding max nad min in a list without using built in functions

l = [2,18,20,45,90,12,285,100]
maximum=l[0]
minimum=l[0]

for i in l:
 if i>maximum:
  maximum = i
 if i<minimum:
  minimum = i 

print("maximum:",maximum)
print("minimum:",minimum)