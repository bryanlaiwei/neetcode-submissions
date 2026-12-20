class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res, path = [], []

        def dfs(left, right):
            if left > n: return
            if left == right and left == n:
                res.append(''.join(path.copy()))
                return
            
            if left < n:
                path.append('(')
                dfs(left + 1, right)
                path.pop()
            
            if left > right:
                path.append(')')
                dfs(left, right + 1)
                path.pop()
        
        dfs(0, 0)
        return res