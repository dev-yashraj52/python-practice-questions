vowels = set('aeiou')
count = 0
word = input("Enter a string: ")

for char in word:
    if(char in vowels):
        count += 1

print(count)