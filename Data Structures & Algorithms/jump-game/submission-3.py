class Solution:
    def canJump(self, nums: List[int]) -> bool:
        goal, idx = len(nums) - 1, len(nums) - 1
        
        while idx >= 0:
            if idx == 0: 
                if idx + nums[idx] >= goal: return True
                else: return False
            if idx + nums[idx] >= goal:
                goal = idx
            idx -= 1
        
