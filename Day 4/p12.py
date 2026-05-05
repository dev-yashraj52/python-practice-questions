number = int(input("Enter Number to find Factorial: "))
fact = 1
for i in range(number,0,-1):
    fact = fact * i
print(fact)