class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        dirs = [(1, 1), (1, -1), (1, 0), (0, 1), (0, -1), (-1, 1), (-1, 0), (-1, -1)]
        ROWS, COLS, q = len(grid), len(grid[0]), deque()

        def bfs():
            count = 0
            while q:
                count += 1
                for _ in range(len(q)):
                    i, j = q.popleft()
                    if i == ROWS - 1 and j == COLS - 1: return count
                    for di, dj in dirs:
                        newI, newJ = i + di, j + dj
                        if 0 <= newI < ROWS and 0 <= newJ < COLS and grid[newI][newJ] == 0:
                            q.append((newI, newJ))
                            grid[newI][newJ] = 1
            
            return -1
        
        if grid[0][0] == 1 or grid[-1][-1] == 1: return -1
        else: 
            q.append((0, 0))
            grid[0][0] = 1
            
        return bfs()
