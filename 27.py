n=19
for i in range(n):
    for j in range(i):
        print(" ",end="")
    for k in range(n-(2*i)):
        print("*",end="")
    print()