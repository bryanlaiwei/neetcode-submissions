class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        largest, current, i = nums[0], 0, 0

        while i < len(nums):
            if current < 0: current = nums[i]
            else: current += nums[i]
            largest = max(largest, current)
            i += 1
        
        return largest