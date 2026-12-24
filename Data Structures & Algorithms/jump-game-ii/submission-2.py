class Solution:
    def jump(self, nums: List[int]) -> int:
        count, i, j = 0, 0, 0

        while j < len(nums) - 1:
            newI = j + 1
            for k in range(i, j + 1):
                j = max(j, k + nums[k])
            i = newI
            count += 1
        
        return count