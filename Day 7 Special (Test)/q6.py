def anagrams(str1,str2):
    sorted_str1 = [i for i in str1]
    sorted_str2 = [i for i in str2]
    sorted_str1.sort()
    sorted_str2.sort()

    if sorted_str1 == sorted_str2:
        return "They are Anagrams"
    else:
        return "Not Anagrams"
    
str1 = input("Enter 1st Word: ").lower()
str2 = input("Enter 2nd Word: ").lower()
print(anagrams(str1,str2))