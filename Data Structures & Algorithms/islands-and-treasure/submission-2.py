from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        #goal is to ensure that each cell returns the distance to the closest treasure chest
        #run BFS by starting the queue at the location of each treasure chest
        #traverse outwards, only to unmarked cells (represented by INF) and mark the cell as +1 of the cell it came from
        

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
    


