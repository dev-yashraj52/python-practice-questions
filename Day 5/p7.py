"""7. Diamond Pattern
   *
  ***
 *****
*******
 *****
  ***
   *
👉 Hint: Two loops (top + bottom)
"""

def printTriangle(level):
    for i in range(level+1):
        for j in range(level-i):
            print("  ", end="")

        for k in range(i*2 - 1):
            print("*",end=" ")

           
        print("")
    for i in range(level-1,0,-1):
        for j in range(level-i, 0, -1):
            print("  ", end="")
        for k in range(i*2-1 ,0,-1):
            print("*",end=" ")
        print("")

printTriangle(10)