"""1. Find Missing Number in Sequence
 Given a list from 1 to N with one number missing
 Find missing number without using sum formula
�� Hint: Use loop + XOR or manual tracking"""

N = 10
correct_list = [number for number in range(1,N+1)]
given_list = [1,2,3,4,6,8,9,10]
missing_list = [number for number in correct_list if not number in given_list]

print(missing_list)

# list = [expression loop condition]

# loop  
#     condition   
#         expression