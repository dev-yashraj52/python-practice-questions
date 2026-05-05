"""Divisible Number Finder
In this task, you will use List comprehensions to create a function that finds all numbers divisible by a given divisor within a specified range.

List comprehensions provide a concise way to create lists in Python. They can be used to apply an expression to each element in a sequence, often replacing loops and map() functions with more readable and compact code.

Your task is to implement the function find_divisibles(start, end, divisor) that takes three parameters:

start: the beginning of the range (inclusive)
end: the end of the range (inclusive)
divisor: the number to check divisibility against
The function should return a list of all numbers within the given range that are divisible by the specified divisor.

For example, if the input is start=1, end=10, and divisor=3, the output should be [3, 6, 9].

Sample 1:
Input
Output
1 10 3
[3, 6, 9]"""


# solution

def find_divisibles(start, end, divisor):
    list = []
    for i in range (start, end+1):
        if(i % divisor == 0):
            list.append(i)
    
    return list

start = int(input("Enter start: "))
end = int(input("Enter end: "))
divisor = int(input("Enter divisor: "))

print(find_divisibles(start,end,divisor))
