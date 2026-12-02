class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow, fast = 0, 0
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast: break
        
        zero = 0
        while True:
            slow = nums[slow]
            zero = nums[zero]
            if slow == zero: return zero

    
# slow fast相遇时，slow走了a + b步，fast走了2（a + b）步，所以a + b和圈内长度属于倍数关系
# 此时zero开始走，zero进圈的时候走a步，slow此时a + b + a步，也就是若干整圈 + a步，那就还是相当于在起点，所以会和zero在起点相遇
