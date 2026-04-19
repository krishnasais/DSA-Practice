"""
a= 5
b=7
temp = a
a = b
b = temp

a,b = b,a
print(a,b)

li = [7,8]
li[0],li[1] = li[1],li[0]
print(li)

li = [7,3,45,53,22,1]
n = len(li)
for i in range(0,n-1):
    didswapped = False
    for j in range(0,n-i-1):
        if li[j] < li[j+1]:
            li[j+1],li[j] = li[j],li[j+1]
            didswapped = True
    print(li)
    if (didswapped == False):
        break
print(li)
"""
li = [7,3,45,53,22,1]
li.sort(reverse=True)
print(li)
