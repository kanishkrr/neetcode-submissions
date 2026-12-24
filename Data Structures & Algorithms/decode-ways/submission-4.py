class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        dp = [0]*(n+1)
        dp[0] = 1
        if n > 0:
            if int(s[0]) > 0:
                dp[1] = 1
            else:
                dp[1] = 0

        for i in range(2, n+1):
            #first check the last character
            c = s[i-1]
            if int(c)>0:
                dp[i]+=dp[i-1]
            c2 = s[i-2:i]
            if 10 <= int(c2) <= 26:
                dp[i]+=dp[i-2]

        return dp[n]