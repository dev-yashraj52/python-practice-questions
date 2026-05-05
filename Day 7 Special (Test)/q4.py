#Function Definition for Second Largest Number
def second_largest(array):
    #sorting array
    array.sort()
    #returning the value of last index - 1
    return array[len(array)-2]

#Take Input from User
array = [int(input(f"Enter List item {number+1}: ")) for number in range(int(input("Enter Size of List: ")))]
#Print and call the function second largest
print(f"Second Largest Number = {second_largest(array)}")