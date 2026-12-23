class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [amount + 1] * (amount + 1)
        dp[0] = 0

        for i in range(amount + 1):
            for face in coins:
                if 0 <= i - face <= amount and dp[i - face] < amount + 1:
                    dp[i] = min(dp[i], dp[i - face] + 1)
        
        return dp[amount] if dp[amount] != amount + 1 else -1 
