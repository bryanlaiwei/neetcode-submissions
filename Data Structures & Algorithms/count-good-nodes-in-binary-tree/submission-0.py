# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(base, curr):
            if not curr: return 0
            count = 0

            if curr.val >= base: 
                base = curr.val
                count += 1 

            return count + dfs(base, curr.left) + dfs(base, curr.right)
        
        return dfs(root.val, root)