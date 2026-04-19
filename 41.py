str = ["hello","boolo","hello","tata"]
dici = {}
for i in str:
    if i not in dici:
        dici[i] = 1
    else:
        dici[i] = dici[i]+1
for i in dici:
    print([i],"=",dici[i])