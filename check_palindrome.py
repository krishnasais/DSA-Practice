stirng= "hello"
ans = " "
n = len(stirng)
for i in range(n-1,-1,-1):
    ans =ans + stirng[i]
print(ans)

if ans == stirng:
    print("it is a palindrome")
else:
    print("not a palindrome")

  

