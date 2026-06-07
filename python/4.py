# Logic Explanation:
# This code checks if a given number is a prime number.
# 1. The function 'prime(num)' returns False if the number is less than 2 (since 0 and 1 are not prime).
# 2. It then checks divisibility from 2 up to the square root of the number.
#    - If any number in this range divides 'num' evenly, it is not prime and returns False.
#    - If no divisors are found, it returns True, meaning the number is prime.
# 3. The user is prompted to enter a number, and the result is printed accordingly.
#
# to check prime number

def prime(num):
    if num < 2:
      return False
    
    for i in range(2, int(num**0.5)+ 1):
         if num % i == 0:
             return False
    
    return True
    
num  = int (input("Enter a number: "))

if prime(num):
    print(num,"is a prime number.")
else:
    print(num,"is not a prime number.")