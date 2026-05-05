correct_password = 'yash123'
attempts = 3
success = False
print("------System------")

while attempts > 0:
    password = input(f"Enter Password [{attempts} left]: ")

    if password == correct_password:
        print("Login Successful!")
        success = True
        break
    else:
        attempts -= 1
        if attempts > 0:
            print("Incorrect")

if not success:
    print("Your Limit Over. You have been locked out.")