list = []
n = int(input("Enter number of elements: "))

for i in range(n):
    element = int(input(f"Enter element {i+1}: "))
    list.append(element)

list.sort(reverse=True)

print(f"Largest Number = {list[0]}")