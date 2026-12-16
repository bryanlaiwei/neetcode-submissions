class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res, path = [], []
        nums.sort()

        def dfs(i, total):
            if total == target: 
                res.append(path.copy())
                return
            if i == len(nums): return
            if total + nums[i] > target: return

            path.append(nums[i])
            dfs(i, total + nums[i])
            path.pop()
            dfs(i + 1, total)
        
        dfs(0, 0)
        return res