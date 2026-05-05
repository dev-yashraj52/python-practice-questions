str1 = input("Enter 1st Word: ").lower()
str2 = input("Enter 2nd Word: ").lower()

match = False

for i in str1:
    for j in str2:
        if i == j:
            match = True
    if not match:
        print("Not an Anagram")
        break

if match:
    print("Anagram")