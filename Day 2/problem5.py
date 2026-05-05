"""Find Largest Number from 3 Numbers"""

print("FIND LARGEST AMONG THREE NUMBERS")
num1 = int(input("Enter Number 1: "))
num2 = int(input("Enter Number 2: "))
num3 = int(input("Enter Number 3: "))

number_list = [num1, num2, num3]
#number_list.sort()
print()
print(sorted(number_list)[-1])





# largest = 0

# if(num1>num2):
#     largest=num1
#     if(num1>num3):
#         largest=num1
#     else:
#         largest=num3
# else:
#     largest= num2
#     if(num2>num3):
#         largest=num2
#     else:
#         largest= num3

# print(f"Largest Number: {largest}")