for i in range(1,51):
    if i<= 1:
        pass
    else:
        isPrime = True
        for j in range(2, int(i**0.5)+1):
            if i % j == 0:
                isPrime = False
        if(isPrime): print(i, end=" ")