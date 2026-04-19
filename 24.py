r=10
c=5
for i in range(r):
    for j in range(c):
        if i+j<=r-1:
            print(" ",end=" ")
        if j==r-1:
            print("###",end="")
    print() 