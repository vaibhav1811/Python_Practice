import random

# random() - returns a random float between 0.0 and 1.0
num1 = random.random()
print(num1)

#
num2 = random.uniform(1, 10)
print(num2)

# randint() - returns a random integer between a and b (inclusive)
num3 = random.randint(1, 100)
print(num3)

#randrange() - returns a randomly selected element from the range created by the arguments
num4 = random.randrange(1, 100, 2)
print(num4)

#random.sample() - returns a list of unique elements chosen from the population sequence or set
num5 = random.sample(range(1, 100), 5)
print(num5)


 
