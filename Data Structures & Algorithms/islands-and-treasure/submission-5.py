class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        ROWS, COLS, q = len(grid), len(grid[0]), deque()

        def bfs():     
            while q:
                for _ in range(len(q)):
                    i, j = q.popleft()
                    for di, dj in dirs:
                        newI, newJ = i + di, j + dj
                        if 0 <= newI < ROWS and 0 <= newJ < COLS:
                            if grid[newI][newJ] == 2147483647:
                                grid[newI][newJ] = grid[i][j] + 1
                                q.append((newI, newJ))

                            
        
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 0: q.append((i, j))
        
        bfs()

        