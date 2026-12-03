class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        ROWS, COLS = len(grid), len(grid[0])

        maxVal = 2 #calculate minutes by subtracting 2
        freshFruit = 0 #number of fresh fruit

        q = collections.deque()

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 1:
                    freshFruit += 1
                elif grid[i][j] == 2:
                    q.append((i, j))

        while q:
            r, c = q.popleft()
            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nr, nc = r+dr, c+dc
                if 0 <= nr < ROWS and 0 <= nc < COLS:
                    
                    if grid[nr][nc]==1:
                        grid[nr][nc] = grid[r][c]+1
                        freshFruit -= 1
                        maxVal = max(grid[nr][nc], maxVal)
                        q.append((nr, nc))

        if freshFruit > 0: return -1

        return maxVal-2

        
        