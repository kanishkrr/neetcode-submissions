from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        #another BFS problem
        #store a counter for minutes, and freshFruit
        #add all of the rotten fruit to the queue for multi-source BFS (similar to treasure problem)
        #traverse through this one level at a time (not just repeatedly)
        #key trick: add freshFruit > 0 to the while loop to ensure that the minutes don't get rounded up or down 

        minutes = 0
        freshFruit = 0
        q = deque()
        ROWS, COLS = len(grid), len(grid[0])

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 1:
                    freshFruit += 1
                if grid[i][j] == 2:
                    q.append((i, j))

        while q and freshFruit > 0:
            for _ in range(len(q)):
                r, c = q.popleft()

                for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                    nr, nc = r+dr, c+dc
                    if 0 <= nr < ROWS and 0 <= nc < COLS:
                        if grid[nr][nc] == 1:
                            grid[nr][nc] = 2
                            freshFruit -= 1
                            q.append((nr, nc))
            minutes += 1

        if freshFruit > 0:
            return -1
        
        return minutes



