"""Password Strength Checker
Write a program:
•Input password
•Conditions:
o At least 8 characters
oContains digit
oContains uppercase
•Print "Strong" or "Weak" """

#solution------------------------------------------------------------------

#declared a function to return score for a password
def calculate_percentage(password):
    
    #50% score will be based upon length and 40% on digit, special character, lower, upper and 10% for spaces
    score = 0

    length = len(password)

    #give score based on length of the password
    if length >= 16: score = 50
    elif length >= 12: score = 40
    elif length >= 8: score = 25
    else: score = 0

    #check for digit, upper and lower in password
    if any(char.isdigit() for char in password): score += 10
    if any(char.isupper() for char in password): score += 10
    if any(char.islower() for char in password): score += 10
    #check for special symbol(not alphanumeric) and not space
    if any(not char.isalnum() and not char.isspace() for char in password): score += 10
    #check for space in the password
    if any(char.isspace() for char in password): score += 10

    #return score as percentage
    return score

#take input from user
password = input("Enter Password: ")
#calling the function to find out the score
score = calculate_percentage(password)

#visual bar with percentage, calculation of progress bar as per score
bar_length = 20
filled = int(bar_length * (score/100))
bar_filled = "█" * filled + "-"*(bar_length-filled)

#print the visual bar with percentage
print(f"Strength: |{bar_filled}| {score}%")