class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        path, res = [], []
        nums.sort()

        def dfs(i):
            res.append(path.copy())

            for j in range(i, len(nums)):
                if j == i or nums[j] != nums[j - 1]:
                    path.append(nums[j])
                    dfs(j + 1)
                    path.pop()
        
        dfs(0)
        return res