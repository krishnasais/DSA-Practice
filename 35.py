nums = [0,1,0,3,0,12]
"""temp = 0
arr = []
for i in nums:
    if i == 0:
        temp = temp+1
for j in nums:
    if j != 0:
        arr.append(j)
arr.append(int(0)*temp)
print(arr)
"""
arr =[]
for i in nums:
    if i != 0:
        arr.append(i)
for j in nums:
    if j == 0:
        arr.append(j)
print(arr)
