"""Menu-Based Calculator
Write a program:
Show options:
1 Add
2 Subtract
3 Multiply
4 Divide
Perform operation based on user choice
Handle divide by zero
"""

#Solution

#isRunning check for loop condition
isRunning = 'Y'
while isRunning.lower() == 'y':
    print("Menu Based Calculator\n------------------------\n\n[1]Add\n[2]Subtract\n[3]Multiply\n[4]Divide\n\nEnter Your Choice: ")
    try:
        choice = int(input())
    except:
        print("Enter a Valid Integer Option\n")
    
    if choice in range(1,5):
        #Take Input for Number 1
        print("Enter Number 1: ")
        #Exception handling for Number 1
        try:
            num1 = float(input())
        except:
            print("Invalid Input\n")

        #Take Input for Number 2
        print("Enter Number 2: ")
        try:
            num2 = float(input())
        except:
            print("Invalid Input\n")
        
        if(choice==1):
            if((num1 + num2) < 0):
                print(f"Sum = {abs(num1+num2)} (Mod Value)")
            else:
                print(f"Sum = {num1+num2}")
        elif(choice==2):
            print(f"Subtract = {num1-num2}")
        elif(choice==3):
            print(f"Multiply = {num1*num2}")
        elif(choice==4):
            if((num1 or num2) == 0):
                print("Division by zero not possible")
            else:
                print(f"Divide = {num1/num2}")

        print("Do You want to use it again? [y/n]: ")
        isRunning = input()
        
    else:
        print("Enter Valid Choice [1-4]\n")