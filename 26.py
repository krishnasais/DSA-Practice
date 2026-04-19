"""
r=4
c=4
for i in range(r):
    for j in range(c):
        if i+j <= r-1:
            print("#",end="")
    print() 
r1=5
c1=5
for i in range(r1):
    for j in range(c1):
        if i+j >=r1-1:
            print("*",end="")
    print()
"""
"""r= 10
c=5
for i in range(r):
    for j in range(c):
        if i+j<=r-1:
            print(" ",end=" ")
    temp = i*2 +1
    for k in range(temp):
        print("*",end=" ")
    print()"""
r=10
c=10
for i in range(r):
    for j in range(c):
        if i+j<=r-1:
            print(" ",end=" ")
    for k in range(i*2+1):
        print("*",end=" ")
    print()  