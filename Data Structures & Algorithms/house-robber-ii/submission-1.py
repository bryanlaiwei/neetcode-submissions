class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1: return nums[0]
        if len(nums) == 2: return max(nums[0], nums[1])

        dp1 = [nums[0], nums[0]]
        dp2 = [0, nums[1]]

        for i in range(2, len(nums)):
            if i != len(nums) - 1: 
                dp1[0], dp1[1] = dp1[1], max(dp1[1], dp1[0] + nums[i])

            dp2[0], dp2[1] = dp2[1], max(dp2[1], dp2[0] + nums[i])
            print(dp1, dp2)
        
        
        return max(dp1[1], dp2[1])