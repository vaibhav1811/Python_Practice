# Factorial of a number using memoization and recursion.

memo = {}

def factorial_memo(n):

    if n == 0 :
        return 1
    if n in memo:
        return memo[n]
    memo[n] = n * factorial_memo(n-1)
    return memo[n]

print(factorial_memo(int(input("Enter a number: "))))
print(memo)
