class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []

        def dfs(idx):
            if idx == 0:
                res.append(nums.copy())
                return

            for i in range(0, idx):
                idx -= 1
                nums[i], nums[idx] = nums[idx], nums[i]
                dfs(idx)
                nums[idx], nums[i] = nums[i], nums[idx]
                idx += 1

        dfs(len(nums))
        return res