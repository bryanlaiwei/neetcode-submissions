class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r, res = 0, len(nums) - 1, nums[0]

        while l <= r:
            mid = (l + r + 1) // 2
            res = min(res, nums[mid])

            if nums[mid] > nums[r]: l = mid + 1
            else: r = mid - 1
        
        return res
