class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        ROWS, COLS, res, count = len(grid), len(grid[0]), 0, 0

        def dfs(r, c):
            nonlocal count
            grid[r][c] = 0
            count += 1
            for dr, dc in dirs:
                newR, newC = r + dr, c + dc
                if 0 <= newR < ROWS and 0 <= newC < COLS and grid[newR][newC] == 1:
                    dfs(newR, newC)
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    dfs(r, c)
                    res = max(res, count)
                    count = 0
        
        return res