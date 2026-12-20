class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res, path = [], []
        nums.sort()

        def dfs(i, add):
            if add > target or i >= len(nums): return
            elif add == target: 
                res.append(path.copy())
                return

            path.append(nums[i])
            dfs(i, add + nums[i])
            path.pop()
            dfs(i + 1, add)
        
        dfs(0, 0)
        return res

            