s="abcd"
ans = 0
for i in range(len(s)-1):
    #print(i,i+1)
    #print(s[i],s[i+1])
    a=ord(s[i])
    b=ord(s[i+1])
    temp = abs(a-b)
    #print(temp)
    ans = ans + temp
print(ans)

