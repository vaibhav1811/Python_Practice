# factorial of a number using for loop

def factorial(num):
    fact = 1
    if num < 0:
        return "Factorial is not defined for negative numbers."
    if num == 0 or num == 1:
        return 1
  
    for i in range (2,num+1):
        fact = fact*i 
    print(f"Factorial of {num} is: {fact}")


factorial(int(input("Enter a number: ")))

