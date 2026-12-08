# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(low, high, node):
            if not node: return True

            if high != None and node.val >= high or low != None and node.val <= low: return False

            newHigh = node.val if not high else min(node.val, high)
            newLow = node.val if not low else max(node.val, low)
            return dfs(low, newHigh, node.left) and dfs(newLow, high, node.right)
        
        return dfs(None, None, root)