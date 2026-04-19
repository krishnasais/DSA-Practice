key = "the quick brown fox jumps over the lazy dog"
temp=97
dici={}
for i in key:
    if i != " " and i not in dici:
        dici[i]=chr(temp)
        temp+=1
message = "vkbs bs t suepuv"
result=""
for i in message:
    if i ==" ":
        result=result+i
    else:
        result= result + dici[i]
print(result)