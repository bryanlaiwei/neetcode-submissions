# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(maxSoFar, node):
            if not node: return 0

            res = 0
            if maxSoFar is None: res = 1
            elif node.val >= maxSoFar: res = 1
            newMaxSoFar = node.val if maxSoFar is None else max(node.val, maxSoFar)
            print(res)

            return res + dfs(newMaxSoFar, node.left) + dfs(newMaxSoFar, node.right)
        
        return dfs(None, root)