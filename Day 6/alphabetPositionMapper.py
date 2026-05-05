"""Alphabet Position Mapper
In this task, you will create a function that maps each letter in a given string to its position in the alphabet. The function should ignore any character that is not a letter and consider both uppercase and lowercase letters.

List comprehensions in Python provide a concise way to create lists based on existing lists or other iterable objects. They allow you to combine loops and conditional statements in a single line of code, making your code more readable and efficient.

For this task, you need to use a list comprehension to create a list of alphabet positions for each letter in the input string. The positions should start from 1 (A = 1, B = 2, ..., Z = 26).

Example: Input: "The sunset sets at twelve o' clock." Output: [20, 8, 5, 19, 21, 14, 19, 5, 20, 19, 5, 20, 19, 1, 20, 20, 23, 5, 12, 22, 5, 15, 3, 12, 15, 3, 11]

Your task is to complete the 'alphabet_position' function using a list comprehension to solve this problem efficiently.

Sample 1:
Input
Output
The sunset sets at twelve o' clock.
[20, 8, 5, 19, 21, 14, 19, 5, 20, 19, 5, 20, 19, 1, 20, 20, 23, 5, 12, 22, 5, 15, 3, 12, 15, 3, 11]
"""

#solution

def positionMapper(sentence):
 
    alphabet = 'abcdefghijklmnopqrstuvwxyz'

    new_list_index = [alphabet.index(char)+1 for char in sentence if char in alphabet]
    return new_list_index


sentence = input("Enter Sentence: ")
print(positionMapper(sentence.lower()))

#List Comprehension = Expression --> Loop --> Condition

'''Logic without Using List Comprehension'''
# for char in sentence:
#     if char in alphabet:
#         position = alphabet.index(char)
#         new_list_index.append(position+1)
