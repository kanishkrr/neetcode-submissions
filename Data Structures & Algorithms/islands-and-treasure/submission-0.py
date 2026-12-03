from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        ROWS, COLS = len(grid), len(grid[0])

        q = deque([])

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j]==0:
                    q.append((i, j))

        while q:
            r, c = q.popleft()
            
            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nr, nc = r+dr, c+dc

                if 0 <= nr < ROWS and 0 <= nc < COLS:
                    if grid[nr][nc] == 2147483647:
                        grid[nr][nc] = grid[r][c]+1
                        q.append((nr, nc))
                    elif grid[nr][nc] > 0:
                        grid[nr][nc] = min(grid[r][c]+1, grid[nr][nc])



