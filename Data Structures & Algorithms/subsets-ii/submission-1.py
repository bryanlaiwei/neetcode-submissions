class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res, path = [], []
        nums.sort()

        def dfs(i):
            res.append(path.copy())
            for j in range(i, len(nums)):
                if not (i != j and nums[j] == nums[j - 1]): 
                    path.append(nums[j])
                    dfs(j + 1)
                    path.pop()
        
        dfs(0)
        return res