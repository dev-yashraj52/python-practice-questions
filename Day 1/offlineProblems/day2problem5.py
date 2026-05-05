""" "Online Shopping Checkout System
Inputs:
•	Total cart amount
•	Membership type (Gold, Silver, None)
Conditions:
•	If amount > 5000:
o	Gold → 30% discount
o	Silver → 20% discount
o	None → 10% discount
•	If amount ≤ 5000:
o	Gold → 10%
o	Others → No discount
•	If final amount < 0 → ""Invalid""
Output:
•	Final payable amount" """

#SOLUTION FROM HERE-----------------------------------------------------------------------------------------

#initialize Variables
totalCartAmount = 0
membershipType = ''

#function used to checkout and give discount
def checkoutCart(totalCartAmount, membershipType):
    #initialize discount as local variable
    discount = 0

    #check for case when amount is greater than 5000
    if totalCartAmount > 5000:
        
        #check if user have GOLD membership
        if membershipType == 'GOLD':
            discount = 0.30

        #check if user have SILVER membership
        elif membershipType == 'SILVER':
            discount = 0.20
        
        #check if user have NONE membership
        elif membershipType == 'NONE':
            discount = 0.10

        #check if invalid or different input, give discount = 0
        else:
            discount = 0
    
    #check for case when amount is less than 5000 and positive
    elif totalCartAmount <= 5000 and totalCartAmount > 0:

        #check if user have GOLD membership
        if membershipType == 'GOLD':
            discount = 0.10

        #check if user have OTHER membership
        else:
            discount = 0
    
    #check for case when amount is less than 5000 and positive
    elif totalCartAmount < 0:
        print("Cart in negative")
    
    #store amount after discount inside finalAmount
    finalAmount = totalCartAmount -(totalCartAmount*discount)

    #check for case when final amount is negative
    if(finalAmount < 0):
        return "Invalid"
    
    #everything is valid then return finalAmount
    else:
        return finalAmount

#Program starts running from here
print("Welcome to Walmart\n----------------\n")
print("Enter Your Cart Amount: ", end="")

#input amount from user
totalCartAmount = float(input())

#input membership type from user
print("Enter Your Membership Type [Gold/Silver/None]: ", end="")
membershipType = (input()).upper()      #upper() is used to capitalize the input provided for user so that no conflict of input


print("Final Amount = ", end="")

#calling function checkout to return finalAmount after discount
print(checkoutCart(totalCartAmount, membershipType))


