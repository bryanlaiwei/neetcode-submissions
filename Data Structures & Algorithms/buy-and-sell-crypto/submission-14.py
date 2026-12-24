class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res, minSoFar, l, r = 0, prices[0], 0, 0

        for r in range(len(prices)):
            minSoFar = min(minSoFar, prices[r])
            res = max(res, prices[r] - minSoFar)
        
        return res