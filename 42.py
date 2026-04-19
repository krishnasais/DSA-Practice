nums = [2,2,1,1,1,2,2]
dici={}
for i in nums:
    if i not in dici:
        dici[i]=1
    else:
        dici[i]=dici[i]+1
#print(dici)
n = (len(nums))/2
m = len(dici)
#for i in dici:
#   if i >= n:
#        print(i)
h =int(7/2)
print(h)
