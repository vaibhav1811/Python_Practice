
def fibonacci():
 a,b = 0,1
 
 while True:
  yield a
  a,b = b, a+b

f1 = fibonacci()
for i in range(10):
 print(next(f1))





"""Why Use a Generator?
Benefit	Explanation
Memory efficient - Doesn't store entire sequence — generates one value at a time
Lazy evaluation -	Values are computed only when needed
Infinite sequences - Can represent infinite sequences without infinite memory
State retention -	Automatically remembers where it left off"""