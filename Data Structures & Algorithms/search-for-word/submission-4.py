class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        def dfs(i, j, idx):
            if idx == len(word): return True
            if (i < 0 or i >= len(board) or 
               j < 0 or j >= len(board[0]) or 
               board[i][j] != word[idx]): return False
            else: 
                board[i][j] = '?'
                res = (dfs(i + 1, j, idx + 1) or 
                      dfs(i - 1, j, idx + 1) or 
                      dfs(i, j + 1, idx + 1) or 
                      dfs(i, j - 1, idx + 1))
                board[i][j] = word[idx]

            return res
        
        for m in range(len(board)):
            for n in range(len(board[0])):
                if dfs(m, n, 0): return True
        
        return False