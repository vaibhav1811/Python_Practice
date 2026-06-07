l=[1,2,4,5,68,9,10]
sum=0

for i in l:
    if i == 10:
        raise Exception("Exception is found")
    else:
        sum += i



#using try except block
# l = [1, 2, 4, 5, 68, 9, 10]
# total = 0

# try:
#     for i in l:
#         if i == 10:
#             raise Exception("Exception is found")
#         total += i
# except Exception as e:
#     print(f"Caught: {e}")

# print("Sum before exception:", total)  # Output: 89