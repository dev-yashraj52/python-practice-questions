"""2. Find Duplicate Without Extra Space
 List contains numbers from 1 to N, one repeated
 Find duplicate using only loops
�� Hint: Modify index mapping OR use cycle detection logic"""

def duplicate(arr):
    duplicate_list = []
    arr.sort()

    for i in range(len(arr)-1):
        if arr[i] == arr[i+1]:
            duplicate_list.append(arr[i])
    return set(duplicate_list)

list_to_check = [int(input(f"Enter Number {number+1} ")) for number in range(int(input("Enter N: ")))]
print(duplicate(list_to_check))



