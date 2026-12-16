class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res, path, add = [], [], 0

        def dfs(i):
            nonlocal add

            if add == target: res.append(path.copy())
            elif add > target: return

            for i in range(i, len(nums)):
                path.append(nums[i])
                add += nums[i]
                dfs(i)
                path.pop()
                add -= nums[i]
        
        dfs(0)
        return res