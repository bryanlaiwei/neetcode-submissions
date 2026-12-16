class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res, path = [], []

        def dfs(start):
            res.append(path.copy())
            
            for i in range(start, len(nums)):
                path.append(nums[i])
                if i < len(nums): dfs(i + 1)
                path.pop()
        
        dfs(0)
        return res