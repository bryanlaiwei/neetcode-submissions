class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        path, res = [], []

        def dfs(idx):
            if len(path) == len(nums):
                res.append(path.copy())
                return

            for i in range(0, idx):
                path.append(nums[i])
                idx -= 1
                nums[i], nums[idx] = nums[idx], nums[i]
                dfs(idx)
                path.pop()
                nums[idx], nums[i] = nums[i], nums[idx]
                idx += 1

        dfs(len(nums))
        return res