class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        largest, current = nums[0], 0

        for num in nums:
            if current < 0: current = num
            else: current += num
            largest = max(largest, current)
        
        return largest