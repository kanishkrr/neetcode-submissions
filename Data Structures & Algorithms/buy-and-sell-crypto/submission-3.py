class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        #in order to find the best time to sell, we should always keep track of the lowest price we came across
        #as we iterate through, we first compare with the lowest and replace if new value is lower
        #then we calculate against the current price and keep track of the amount of profit it generates
        #compare it with a maxProfit variable, and return that at the end

        lowest = prices[0]
        maxProfit=0
        for num in prices:
            lowest=min(num, lowest)
            profit=num-lowest
            maxProfit=max(maxProfit,profit)
        return maxProfit