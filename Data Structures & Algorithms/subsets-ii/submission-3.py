class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        path, res = [], []
        nums.sort()

        def dfs(i):
            if i >= len(nums):
                res.append(path.copy())
                return

            path.append(nums[i])
            dfs(i + 1)
            path.pop()
            jump = 1
            while i + jump < len(nums) and nums[i] == nums[i + jump]:
                jump += 1
            dfs(i + jump)
        
        dfs(0)
        return res