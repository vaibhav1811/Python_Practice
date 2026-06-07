def armstrong(n):           # Define a function to check if a number is Armstrong
  sum=0                     # Initialize sum to 0 to store the sum of cubes of digits
  temp=n                    # Store original number in temp variable to preserve n
  while temp>0:             # Loop until all digits are processed
    digit=temp%10           # Extract the last digit using modulo (remainder when divided by 10)
    sum+=digit**3           # Cube the digit and add to sum
    temp//=10               # Remove the last digit using integer division
  if n==sum:                # Check if original number equals calculated sum
    return "armstrong number"   # Return this if it's an Armstrong number
  else:
    return "not armstrong number"  # Return this if it's not an Armstrong number
  
n=int(input("enter a number: "))  # Take input from user and convert to integer
print(armstrong(n))                # Call the function and print the result