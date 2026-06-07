
def second_high(l):
  if l[0] > l[1]:
    first = l[0]
    second = l[1]
  else:
    first = l[1]
    second = l[0]
  for i in range(2, len(l)):
    if l[i] > first:
      second = first
      first = l[i]
    elif l[i] > second and first != l[i]:
      second = l[i]
  return second


l=[12,4,5,65,78,92,36,18,20,18,78,92,36,18,20,18]
print(second_high(l))