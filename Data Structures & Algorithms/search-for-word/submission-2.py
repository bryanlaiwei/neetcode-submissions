class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        path, res = [], []

        def dfs(i, j, idx):
            if ''.join(path) == word: return True
            if i < 0 or i >= len(board) or j < 0 or j >= len(board[0]): return False
            if board[i][j] != word[idx]: return False
            else: 
                path.append(board[i][j])
                board[i][j] = board[i][j] + '?'
                res = dfs(i + 1, j, idx + 1) or dfs(i - 1, j, idx + 1) or dfs(i, j + 1, idx + 1) or dfs(i, j - 1, idx + 1)
                path.pop()
                board[i][j] = board[i][j][0]

            return res
        
        for m in range(len(board)):
            for n in range(len(board[0])):
                if board[m][n] == word[0]:
                    if dfs(m, n, 0): return True
        
        return False