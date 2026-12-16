class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res, path = [], []
        nums.sort()

        def dfs(i, add):
            if add == target: 
                res.append(path.copy())
                return

            for i in range(i, len(nums)):
                if add + nums[i] > target: break

                path.append(nums[i])
                dfs(i, add + nums[i])
                path.pop()
        
        dfs(0, 0)
        return res