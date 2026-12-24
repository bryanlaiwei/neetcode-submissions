class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [amount + 1] * (amount + 1)
        dp[0] = 0

        for i in range(1, len(dp)):
            for j in range(len(coins)):
                if 0 <= i - coins[j] <= amount:
                    dp[i] = min(dp[i], dp[i - coins[j]] + 1)
        
        print(dp)
        return dp[-1] if dp[-1] != amount + 1 else -1