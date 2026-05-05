def GCD(number1,number2):
    while True:

        if number2 % number1 == 0:
            return number1
            break
        else:
            number1, number2 = number2%number1, number1

number1 = int(input("Enter Number 1: "))
number2 = int(input("Enter Number 2: "))

print("GCD = ",GCD(number1,number2))