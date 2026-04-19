nums = [1,2,2,4]
s= set(nums)
#print(s)
for i in range(len(nums)):
    if i != nums[i+1]:
        print(nums.index(i))