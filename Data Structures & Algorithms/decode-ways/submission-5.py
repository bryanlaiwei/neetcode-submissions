class Solution:
    def numDecodings(self, s: str) -> int: 
        if s[0] == '0': return 0
        if len(s) == 1: return 1
        dp = [1, 1]

        for i in range(1, len(s)):
            if s[i] == '0':
                if int(s[i - 1]) > 2 or int(s[i - 1]) == 0: return 0
                dp[0], dp[1] = dp[1], dp[0]
            elif s[i] != '0' and s[i - 1] != '0' and int(s[i - 1]) * 10 + int(s[i]) <= 26:
                dp[0], dp[1] = dp[1], dp[1] + dp[0]
            else: dp[0], dp[1] = dp[1], dp[1]
        
        return dp[1]