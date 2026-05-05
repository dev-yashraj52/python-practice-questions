""" Student Result System
🔹 Problem Statement
Input marks of 5 subjects
Conditions:
Any subject < 35 → Fail
Otherwise calculate percentage
Grade:
≥ 75 → Distinction
≥ 60 → First Class
≥ 50 → Second Class
Else → Pass
"""

try:
    percentage = 0
    fail_flag = 0
    marks = [int (x) for x in input("Enter Marks of Five Subjects: ").split()][:5]
    

    for mark in marks:
        if(mark>0):
            if mark<35 : 
                fail_flag = 1 
                break
            else:
                percentage+=mark
        else:
            print("Marks can only be in Positive")
            exit()
    percentage/=5

    if(fail_flag):
        print("Fail")
    else:
        if(percentage>=75): print("Distinction")
        elif(percentage>=60): print("First Class")
        elif(percentage>=50): print("Second Class")
        else: print("Pass")
    
except ValueError:
    print("Only Integer Value is Accepted")