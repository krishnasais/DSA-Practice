li = ["++x","x++","--x","x--"]
x = 0
for i in range(len(li)):
    temp = li[i]
    if temp == "++x" or temp == "x++":
        x = x + 1
    else:
        x = x - 1
print(x) 