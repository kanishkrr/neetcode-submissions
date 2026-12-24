class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [0]*(n+1)
        dp[0] = nums[0]
        if n > 1:
            dp[1] = max(nums[0], nums[1])
        #so i can start at dp0 or dp1, and from there either take nothing or rob the house 1 down
        #so its current house + i-2 house, or i-1 house (max of both values)

        for i in range(2, n):
            dp[i] = max(nums[i]+dp[i-2], dp[i-1])
        
        return dp[n-1]