class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        path, res = [], []
        nums.sort()

        def dfs(i, add):
            if add == target: res.append(path.copy())

            for j in range(i, len(nums)):
                if add + nums[j] > target: break

                path.append(nums[j])
                dfs(j, add + nums[j])
                path.pop()
        
        dfs(0, 0)
        return res