# find the pair with a given number in a list

# ========== Approach 1: O(n²) - Brute Force ==========
list1 = [8, 7, 2, 3, 5, 1]
n = len(list1)
k = 10

found = False  # Flag to track if pair found
for i in range(n):
    for j in range(i+1, n):
        if (list1[i] + list1[j]) == k:
            print(f"Pair found: {list1[i]}, {list1[j]}")
            found = True

# If no pair exists, print this
if not found:
    print("No pair found that sums to", k)


# ========== Approach 2: O(n) - Simple List Version ==========
# Simple idea: For each number, ask "Have I already seen the number I need?"

list2 = [8, 7, 2, 3, 5, 1]
target = 10

seen = []  # List to store numbers we've seen so far

for num in list2:
    need = target - num  # What number do I need to reach target?
    
    if need in seen:  # Have I seen this needed number before?
        print(f"Pair found: {need}, {num}")
    else:
        seen.append(num)  # No match, so remember this number for future

if not found:
    print("No pair found that sums to", target)
