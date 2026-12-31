class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        path, res = [], []

        def dfs(left):
            if left < 0 or left > n * 2 - len(path): return
            if len(path) == 2 * n:
                res.append(''.join(path))
                return
            
            path.append('(')
            dfs(left + 1)
            path.pop()
            path.append(')')
            dfs(left - 1)
            path.pop()
        
        dfs(0)
        return res