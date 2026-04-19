r=20
c=30
for i in range(r):
    for j in range(c):
        if i!=j:
            print(" ",end=" ")
        else:
            print("#",end=" ")
    print()