class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [0]*(amount+1)
        
        for i in range(1, amount+1):
            #loop through each amount, build up dp cache
            lowest = float('inf')
            for coin in coins:
                #for each coin, subtract that coin from amount --> gives us a number to come from
                #that number contains the fewest amount of coins, and we add 1 to get to current number
                if i-coin>=0:
                    lowest = min(dp[i-coin]+1, lowest)
            dp[i] = lowest

        return dp[amount] if dp[amount] != float('inf') else -1
        