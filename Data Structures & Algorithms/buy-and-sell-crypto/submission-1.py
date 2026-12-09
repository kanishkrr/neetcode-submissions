class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        lowest = prices[0]
        maxProf = 0

        for price in prices:
            profit = price-lowest
            maxProf = max(maxProf, profit)
            lowest = min(price, lowest)

        return maxProf
