class Solution:
    def canJump(self, nums: List[int]) -> bool:
        farthest = 0
        
        for i in range(len(nums)):
            if i > farthest: return False  
            if farthest >= len(nums) - 1: return True
            farthest = max(i + nums[i], farthest)
            

        return False