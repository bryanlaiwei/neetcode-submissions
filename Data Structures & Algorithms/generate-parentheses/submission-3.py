class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        path, res = [], []

        def dfs(left):
            if left < 0 or left > n or len(path) > 2 * n: return
            if len(path) == 2 * n and left == 0:
                res.append(''.join(path.copy()))
                return
            
            path.append('(')
            dfs(left + 1)
            path.pop()
            path.append(')')
            dfs(left - 1)
            path.pop()
        
        dfs(0)
        return res