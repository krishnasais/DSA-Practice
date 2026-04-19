nums = [7,1,5,4]
minval = min(nums)
#print(minval)
min_index = nums.index(minval)
#print(min_index)
maxval = 0
for i in range(min_index,len(nums)):
    maxval = max(maxval,nums[i])
print(maxval)
print(len(nums))