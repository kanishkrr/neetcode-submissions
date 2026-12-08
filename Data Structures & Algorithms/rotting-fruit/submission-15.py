from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        timer = 0
        q = deque()
        ROWS, COLS = len(grid), len(grid[0])
        ff = 0
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j]==2:
                    q.append((i, j))
                elif grid[i][j]==1:
                    ff+=1

        while q and ff>0:
            for _ in range(len(q)):
                r, c = q.popleft()
                for dr, dc in directions:
                    nr, nc = r+dr, c+dc
                    if 0 <= nr < ROWS and 0 <= nc < COLS:
                        if grid[nr][nc] == 1:
                            grid[nr][nc] = 2
                            ff-=1
                            q.append((nr, nc))
            timer+=1

        if ff>0:
            return -1
        return timer
