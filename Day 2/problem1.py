"""🔹 Problem Statement
Design a program that:
Takes account balance and withdrawal amount
Checks:
If withdrawal > balance → print "Insufficient Funds"
If withdrawal % 100 != 0 → print "Enter amount in multiples of 100"
Otherwise, deduct and print remaining balance
"""

#SOLUTION

isRunning = 'Y'

account = {'1111': {'name': 'Yash','pin': 1234, 'expiry': 202606, 'balance': 5000.0},
           '2222': {'name': 'Anant','pin': 4321, 'expiry': 202508, 'balance': 8000.0},}

currentDate = 202604

def withdrawMoney(withdrawalAmount):
    global account

    if(account[account_number]['expiry']) < currentDate:
        print("\nYour Card is Expired! Contact Bank")
    else:
        if(account[account_number]['balance'] and withdrawalAmount > 0):
            if(withdrawalAmount>account[account_number]['balance']):
                print("Insufficient Funds")
            else:
                if(withdrawalAmount % 100 != 0):
                    print("Enter amount in multiples of 100")
                else:
                    account[account_number]['balance'] -= withdrawalAmount
                    viewBalance()
        else:
            print("Balance or Withdrawal Amount cannot be zero or in negative")

def viewBalance():
    print("Current Balance :", end="")
    print(account[account_number]['balance'])

def addBalance():
    global account

    if(addBalanceAmount > 0):
            account[account_number]['balance']+=addBalanceAmount
            viewBalance()
    else:
        print("You cannot add negative or zero amount")

    

account_number = input("Enter Your Account Number: ")
pin= int(input("Enter Your PIN: "))

if(account_number in account and account[account_number]['pin'] == pin):

    print(f"\n----------------------------------------------\nHello {account[account_number]['name']}\n")

    while(isRunning == 'Y'):
        print("\n----------------------------------------------\n\n [1]View Your Balance\n [2]Withdrawal Money\n [3]Add Money\n")
        choice = int(input("Select Option: "))

        if(choice in range(1,4)):
            if(choice == 1):
                viewBalance()
            elif(choice == 2):
                withdrawalAmount = int(input("Enter the Amount You Want to Withdraw: "))
                withdrawMoney(withdrawalAmount)
            elif(choice ==3):
                addBalanceAmount = int(input("Enter Amount to add: "))
                addBalance()
            else:
                print("INVALID OPTION")

        isRunning = (input("\nDo you want to Use Again[Y/n]: ")).upper()

else:
    print("Account Number or PIN doesn't match")
