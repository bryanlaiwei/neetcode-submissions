class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        path, res = [], []

        def dfs(left, right):
            if len(path) == 2 * n:
                if left == right: res.append(''.join(path))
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