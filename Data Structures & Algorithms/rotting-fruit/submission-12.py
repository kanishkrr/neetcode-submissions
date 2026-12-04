from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        ROWS, COLS = len(grid), len(grid[0])

        #multi source bfs starting at all the rotten oranges

        q = deque()
        freshFruit = 0
        minutes = 0

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 2:
                    q.append((i, j))
                elif grid[i][j] == 1:
                    freshFruit += 1

                    # 2 1 1 
                    # 1 1 0
                    # 0 1 1

        while q and freshFruit > 0:
            for _ in range(len(q)):
                r, c = q.popleft()
                for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    nr, nc = r+dr, c+dc

                    if 0 <= nr < ROWS and 0 <= nc < COLS:
                        if grid[nr][nc] == 1 and grid[r][c] == 2:
                            freshFruit -= 1
                            grid[nr][nc] = 2
                            q.append((nr, nc))
            minutes += 1

        if freshFruit > 0:
            return -1

        return minutes

                    

       

        
        