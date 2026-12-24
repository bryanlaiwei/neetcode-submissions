class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        INF, ROWS, COLS, q = 2147483647, len(grid), len(grid[0]), deque()

        def bfs():
            while q:
                r, c = q.popleft()
                for dr, dc in dirs:
                    newR, newC = r + dr, c + dc
                    if 0 <= newR < ROWS and 0 <= newC < COLS and grid[newR][newC] == INF:
                        grid[newR][newC] = grid[r][c] + 1
                        q.append((newR, newC))

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0: q.append((r, c))
        
        bfs()
        