"""
n=5
li =[]
for i in range(n):
    li.append(int(input("Enter a number: ")))
print(li) 


n=5
li=[i for i in range(n)]
print(li)
"""
li = "mam"
print(li[::-1])

if li == li[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")