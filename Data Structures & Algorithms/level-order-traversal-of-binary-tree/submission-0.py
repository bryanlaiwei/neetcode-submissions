# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root: return []

        res = [[root.val]]
        q = deque([[root]])

        while q:
            lst = []
            valLst = []
            nodeLst = q.popleft()
            for node in nodeLst:
                if node.left: 
                    lst.append(node.left)
                    valLst.append(node.left.val)
                if node.right: 
                    lst.append(node.right)
                    valLst.append(node.right.val)
            
            if lst and valLst: 
                q.append(lst)
                res.append(valLst)
        
        return res