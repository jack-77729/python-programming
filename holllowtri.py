n=5
for j in range(n):
    for i in range(j):
        if i==0 or j==n-1 or i-1==i:
           print("*",end=" ")
        else:
            print(" ",end=" ")
    print()       