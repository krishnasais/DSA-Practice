nums = [3,0,1]
sum = 0
n = len(nums)
for i in nums:
    sum = sum+i
total_sum = ((n*(n+1))/2)
print(total_sum - sum)