list1=[12,45,23,1,90,80,65,18,16,18]
n = len(list1)

for i in range(n):
 for j in range(i+1,n):
  if list1[i]>list1[j]:
   list1[i],list1[j]=list1[j],list1[i]

print(list1)