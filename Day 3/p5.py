number = int(input("Enter a number to check for Palindrome: "))

temp = abs(number)

reversed_number = 0

while(temp != 0):
    digit = temp % 10
    reversed_number = (reversed_number * 10) + digit
    temp = temp//10

if(reversed_number == number):
    print("Yay Palindrome")
else:
    print("Not Palindrome")