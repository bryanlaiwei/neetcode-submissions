class Solution:
    def numDecodings(self, s: str) -> int: 
        if s[0] == '0': return 0
        dp = [1, 1]

        for i in range(1, len(s)):
            cur = 0
            if s[i] != '0':
                cur += dp[1]
            if 10 <= int(s[i]) + int(s[i - 1]) * 10 <= 26:
                cur += dp[0]
            if cur == 0: return 0
            dp[0], dp[1] = dp[1], cur
        
        return dp[1]