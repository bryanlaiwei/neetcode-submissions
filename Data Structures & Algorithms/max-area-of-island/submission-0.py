class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        ROWS, COLS, res, area = len(grid), len(grid[0]), 0, 0

        def dfs(i, j):
            nonlocal area
            if i < 0 or i >= ROWS or j < 0 or j >= COLS or grid[i][j] == 0: return

            grid[i][j] = 0
            area += 1
            for di, dj in dirs:
                dfs(i + di, j + dj)

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 1:
                    dfs(i, j)
                    res = max(res, area)
                    area = 0

        return res