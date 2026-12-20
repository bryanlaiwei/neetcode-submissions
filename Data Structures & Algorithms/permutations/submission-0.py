class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res, path = [], []

        def dfs(lst):
            if len(path) == len(nums):
                res.append(path.copy())
                return
            
            for i in range(0, len(lst)):
                path.append(lst[i])

                newLst = []
                for j in range(0, len(lst)):
                    if j != i: newLst.append(lst[j])

                dfs(newLst)
                path.pop()
        
        dfs(nums)
        return res