jewels1 = "aA"
stones1 = "aAAbbbb"
jewels = list(jewels1)
stones = list(stones1)
count=0
#print(stones)
dici={}
for i in stones:
    if i not in dici:
        dici[i]=1
    else:
        dici[i]+=1

for j in jewels:
    if j in dici:
        count=count+ dici[j]
print(count)