print("What do you want to print.\n\n[1]Triangle [2]Inverted Triangle")
choice = int(input("Enter Your Choice: "))

rows = int(input("Enter number of rows: "))

if choice == 1:
    print("\n----Normal Triangle----")
    for i in range(1, rows+1):
        print(" " * (rows - i) + "* " * i)
elif choice == 2:
    print("\n----Inverted Triangle----")
    for i in range(rows, 0, -1):
        print(" " * (rows - i) + "* " * i)

