class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        seen, count = set(), 0

        def dfs(x, y):
            if (x < 0 or x >= len(grid) or 
               y < 0 or y >= len(grid[0]) or
               (x, y) in seen or grid[x][y] == "0"):
                return

            seen.add((x, y))
            directions = [(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)]
            for direction in directions: 
                dfs(direction[0], direction[1])

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if (i, j) not in seen and grid[i][j] != "0":
                    dfs(i, j)
                    count += 1

        return count