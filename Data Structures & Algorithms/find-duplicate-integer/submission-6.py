class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        zero, slow, fast = 0, 0, 0
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast: break
        
        while True:
            zero = nums[zero]
            slow = nums[slow]
            if zero == slow: return zero