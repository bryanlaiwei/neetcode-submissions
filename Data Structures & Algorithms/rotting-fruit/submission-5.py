class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        ROWS, COLS, q, healthy, time = len(grid), len(grid[0]), deque(), 0, 0

        def bfs():
            nonlocal healthy, time
            while q:
                for _ in range(len(q)):
                    i, j = q.popleft()
                    for di, dj in dirs:
                        newI, newJ = i + di, j + dj
                        if 0 <= newI < ROWS and 0 <= newJ < COLS and grid[newI][newJ] == 1:
                            grid[newI][newJ] = 2
                            q.append((newI, newJ))
                            healthy -= 1
                if q: time += 1
                if healthy == 0: return time

            return time if healthy == 0 else -1
        
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 2: q.append((i, j))
                elif grid[i][j] == 1: healthy += 1
        
        return bfs()
        