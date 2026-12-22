class Solution:
    def climbStairs(self, n: int) -> int:
        dp = [0, 1, 2]
        for i in range(3, n + 1):
            dp[0], dp[1] = dp[1], dp[2]
            dp[2] = dp[0] + dp[1]
        
        return dp[-1] if n > 2 else dp[n]

