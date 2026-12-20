class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        path, res = [], []
        nums.sort()

        def dfs(i, add):
            if add > target: return
            elif add == target:
                res.append(path.copy())
                return
            
            for j in range(i, len(nums)):
                path.append(nums[j])
                dfs(j, add + nums[j])
                path.pop()
        
        dfs(0, 0)
        return res