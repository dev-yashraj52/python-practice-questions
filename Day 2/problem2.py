"""🔹 Problem Statement
Write a program to:
Take principal, rate, and time
Calculate simple interest
Print total amount
"""

principal = float(input("Enter Principal Amount: " ))
rate = float(input("Enter Rate Amount [In Percentage%]: " ))
time = float(input("Enter Time in Years: " ))

if(principal and rate and time > 0):
    simple_interest = (principal*rate*time)/100
    print("Simple Interest is : ", end="")
    print(simple_interest)
    print("Total Amount: ", end="")
    print(simple_interest+principal)
else:
    print("Principal or rate or time cannot be negative or zero")

