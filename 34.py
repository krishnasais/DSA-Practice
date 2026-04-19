arr = [17,18,5,4,6,1]
n = len(arr)
for i in range(n):
    temp = 0
    for j in range(i+1,n):
        temp = max(temp,arr[j])
        arr[i] = temp
    print(arr)
