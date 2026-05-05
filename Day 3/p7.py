word = input("PALINDROME CHECKER\n---------------------\n\nEnter Your Palindrome: ")
length = len(word)

flag_palindrome = 0

for i in range(0, int(length/2)):
    if word[i] == word[length-i-1]:
        flag_palindrome = 1
    else:
        flag_palindrome = 0

if(flag_palindrome):
    print("Yeah! Palindrome")
else:
    print("Not Palindrome")
