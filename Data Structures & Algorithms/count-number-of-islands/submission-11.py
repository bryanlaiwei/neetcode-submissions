class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        ROWS, COLS, count = len(grid), len(grid[0]), 0

        def dfs(r, c):
            if grid[r][c] == '0': return
            if grid[r][c] == '1': grid[r][c] = '0'

            for dr, dc in dirs:
                newR, newC = r + dr, c + dc
                if 0 <= newR < ROWS and 0 <= newC < COLS and grid[newR][newC] == '1':
                    dfs(newR, newC)
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == '1': 
                    dfs(r, c)
                    count += 1
        
        return count