# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        i = 0
        d = {}
        for j in range(len(inorder)):
            d[inorder[j]] = j
        
        def helper(l, r):
            nonlocal i
            if l > r: return None

            fst = preorder[i]
            pos = d[fst]
            i += 1

            root = TreeNode(fst)
            root.left = helper(l, pos - 1)
            root.right = helper(pos + 1, r)

            return root
        
        return helper(0, len(inorder) - 1)