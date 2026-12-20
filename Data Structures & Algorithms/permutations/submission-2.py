class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []

        def dfs(idx):
            if idx + 1 == len(nums):
                res.append(nums.copy())
                return
            
            for i in range(idx, len(nums)):
                nums[i], nums[idx] = nums[idx], nums[i]
                dfs(idx + 1)
                nums[idx], nums[i] = nums[i], nums[idx]
        
        dfs(0)
        return res