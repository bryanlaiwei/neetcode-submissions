class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []

        def dfs(idx):
            if idx == 0:
                res.append(nums.copy())
                return

            for i in range(0, idx):
                nums[i], nums[idx - 1] = nums[idx - 1], nums[i]
                dfs(idx - 1)
                nums[idx - 1], nums[i] = nums[i], nums[idx - 1]

        dfs(len(nums))
        return res