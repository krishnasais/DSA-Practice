s = "aa"
n = len(s)
for i in range(n):
    if s[i]== s[n-i-1]:
        print("palindrome")
        break
    else:
        print("not a palindrome")
        break