prices = [7,1,5,3,6,4]
low = min(prices)
low_index = prices.index(low)
max_value = prices[low_index]
def profit(prices):
    for i in range(low_index,len(prices)):
        if prices[i] > max_value:
            max_value = prices[i]
            return max_value - low
        else:
            return 0