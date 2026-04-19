arr = [1, 3, 2, 5, 4]
ans = 0
for i in range(len(arr)):
    val = arr[i]
    ans =  max(ans, val)
print(ans)