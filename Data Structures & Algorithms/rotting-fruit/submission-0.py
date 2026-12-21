class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        ROWS, COLS, q, fresh = len(grid), len(grid[0]), deque(), 0

        def bfs(fresh):
            time = 0
            while q:
                for _ in range(len(q)):
                    i, j = q.popleft()
                    for di, dj in dirs:
                        newI, newJ = i + di, j + dj
                        if (
                            newI >= 0
                            and newI < ROWS
                            and newJ >= 0
                            and newJ < COLS
                            and grid[newI][newJ] == 1
                        ):
                            q.append((newI, newJ))
                            grid[newI][newJ] = 2
                            fresh -= 1
                if q: time += 1
            return time if fresh == 0 else -1 

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2: q.append((i, j))
                elif grid[i][j] == 1: fresh += 1

        return bfs(fresh)
