class Solution:
    def jump(self, nums: List[int]) -> int:
        jump, i, j = 0, 0, 0

        while j < len(nums) - 1:
            jCpy = j
            for k in range(i, j + 1):
                j = max(k + nums[k], j)
            i = jCpy + 1
            jump += 1
        
        return jump
            