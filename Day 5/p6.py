"""
6. Hollow Pyramid Pattern
   *
  * *
 *   *
*******
👉 Hint: Combine spaces + boundary conditions
"""

        #     *         i=1, j=1
        #    ***        i=2, j=1,2,3
        #   *****       i=3, j=1,2,3,4,5
        #  *******      i=4, j=1,2,3,4,5,6,7
        # *********     i=5, j=1,2,3,4,5,6,7,8,9

def printTriangle(level):
    for i in range(level+1):
        for j in range(level-i):
            print("  ", end="")
        for k in range(i*2 - 1):
            
            if(k==0 or k==i*2-2 or i==level):
                print("*",end=" ")
            else:
                print(" ",end=" ")
        print("")

printTriangle(4)