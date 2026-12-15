class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        lowest = prices[0]
        maxProfit=0
        for num in prices:
            lowest=min(num, lowest)
            profit=num-lowest
            maxProfit=max(maxProfit,profit)
        return maxProfit