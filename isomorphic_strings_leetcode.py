s = "paper"
t = "title"
"""
x=0
dici1={}
for i in s:
    if i not in dici1:
        dici1[i]=x+1

"""
dici2={}
x=0
for i in t:
    if i not in dici2:
        dici2[i]=1
    else:
        dici2[i]+=1
"""

print(dici1)
#print(dici2)
"""

dici={}
rev={}
iso = True
for i in range(len(s)):
    ch1=s[i]
    ch2=t[i]
    if ch1 not in dici and ch2 not in rev:
        dici[ch1]=ch2
        rev[ch2]=ch1
    elif (ch1 in dici and dici[ch1]!=ch2):
        iso = False
        break
    elif (ch2 in rev and rev[ch2]!=ch1):
        iso = False
        break
print(iso)
