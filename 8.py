s="Manikanta"
n = len(s)
ans = " "
for i in range (n-1,-1,-1):
    ans = ans + s[i]

print(ans)

print(s[::-1]) #Slicing method to reverse a string