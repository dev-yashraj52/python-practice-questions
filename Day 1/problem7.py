data = input("Enter a string or number: ")

if data == data[::-1]:
    print("It is a palindrome.")
else:
    print("It is not a palindrome.")