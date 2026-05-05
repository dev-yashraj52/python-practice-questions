"""Question 3: Electricity Bill Calculator
🔹 Problem Statement
Calculate bill based on units:
First 100 units → ₹5/unit
Next 100 → ₹7/unit
Above 200 → ₹10/unit
"""

#Solution

try:
    units_consumed = int(input("Enter Units Consumed: "))
    if(units_consumed >= 0):
        if(units_consumed >= 0 and units_consumed <=100):
            print(f"Total Bill: Rs.{units_consumed*5}")
        elif(units_consumed >= 100 and units_consumed<=200):
            print(f"Total Bill: Rs.{(100*5)+((units_consumed-100)*7)}")
        else:
            print(f"Total Bill: Rs.{(100*5)+(100*7)+((units_consumed-200)*10)}")
    else: 
        print("Units Consumed cannot be negative")
except ValueError:
    print("Unit can be in whole number only")