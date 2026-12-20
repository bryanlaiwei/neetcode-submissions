class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        largest, current, i, j = nums[0], 0, 0, 0

        while j < len(nums):
            if current < 0:
                current = nums[j]
            else:
                current += nums[j]
            largest = max(largest, current)
            j += 1
        
        return largest