"""
count = 0
for i in range(len(nums)):
    for j in (i+1,len(nums)):
        if nums[i] == nums[j]:
            count +=1
print(count)

nums1=[1,1,1,1]
n=len(nums1)
print(n*(n-1)//2)

"""
nums = [1,2,3,1,1,3]
dici={}
count =0
for i in nums:
    if i not in dici:
        dici[i]=1
    else:
        dici[i]+=1
for i in dici:
    n= dici[i]
    temp = n*(n-1)//2
    count = count + temp
print(count)