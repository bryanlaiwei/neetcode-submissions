class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        ROWS, COLS, q, count = len(grid), len(grid[0]), deque(), 0

        def bfs(x, y):
            q.append((x, y))

            while q:
                x, y = q.popleft()

                for direction in directions:
                    newX, newY = x + direction[0], y + direction[1]
                    if not (
                        newX < 0
                        or newX >= ROWS
                        or newY < 0
                        or newY >= COLS
                        or grid[newX][newY] == "0"
                    ):
                        q.append((newX, newY))
                        grid[newX][newY] = "0"

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == "1":
                    bfs(i, j)
                    count += 1

        return count
