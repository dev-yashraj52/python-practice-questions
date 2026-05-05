number1 = int(input("Enter 1st Number: "))
number2 = int(input("Enter 2nd Number: "))

greater_num = max(number1,number2)

while True:
    if(greater_num % number1 == 0 and greater_num % number2 == 0):
        lcm = greater_num
        break

    greater_num+=1

print(f"LCM of {number1} and {number2} is {greater_num}")