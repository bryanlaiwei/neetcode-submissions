class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1: return nums[0]
        if len(nums) == 2: return max(nums[0], nums[1])

        dp, maxSoFar = [nums[0], nums[1]], nums[0]
        for i in range(2, len(nums)):
            dp[0], dp[1] = dp[1], max(dp[-2], maxSoFar) + nums[i]
            maxSoFar = max(dp[0], maxSoFar)
        
        return max(maxSoFar, dp[1])
        

