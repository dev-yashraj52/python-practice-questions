print("Enter Your Password: ")
password = input()

has_length = len(password) >= 8
has_digit = False
has_upper = False


for char in password:
    if char.isdigit():
        has_digit = True
    if char.isupper():
        has_upper = True

if has_length and has_digit and has_upper:
    print("Strong")
else:
    print("Weak")

    if not has_length:
        print("Password should be atleast 8 character")
    elif not has_digit:
        print("Password must have one digit")
    elif not has_upper:
        print("Password must have one Capital letter")