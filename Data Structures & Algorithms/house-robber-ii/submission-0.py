class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)-1
        if n==0:
            return nums[0]
        numsFirst = nums[:-1]
        numsSecond = nums[1:]
        dp = [0]*n
        dpTwo = [0]*n

        dp[0] = numsFirst[0]
        dpTwo[0] = numsSecond[0]
        if n>1:
            dp[1] = max(numsFirst[0], numsFirst[1])
            dpTwo[1] = max(numsSecond[0], numsSecond[1])
        
        for i in range(2, n):
            dp[i] = max(dp[i-1], dp[i-2]+numsFirst[i])
            dpTwo[i] = max(dpTwo[i-1], dpTwo[i-2]+numsSecond[i])
        
        return max(dp[n-1], dpTwo[n-1])