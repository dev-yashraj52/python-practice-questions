number = int(input("Find fibonacci series upto Nth Term\n\nEnter Nth Value:  "))
fibonacci_prev = 0
fibonacci_current = 1
i=1
while i<number:
    if(i>2):
        fibonacci_prev, fibonacci_current = fibonacci_current, fibonacci_current + fibonacci_prev
        print(fibonacci_current, end=" ")
        i+=1
    elif(i==1):
        print(fibonacci_prev, end=" ")
        i+=1
    elif(i==2):
        print(fibonacci_current, end=" ")
        i+=1