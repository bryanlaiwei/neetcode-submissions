class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        path, res = [], []

        def dfs(used):
            if len(path) == len(nums): res.append(path.copy())

            for i in range(0, len(nums)):
                if nums[i] not in used:
                    path.append(nums[i])
                    used.add(nums[i])
                    dfs(used)
                    used.remove(nums[i])
                    path.pop()
        
        dfs(set())
        return res