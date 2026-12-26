class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        #similar to number of islands
        #cycle through the grid, and for every cell that is equal to 1, run DFS to fully eliminate that island
        #prior to running DFS, keep a variable, area, that tracks the area of the island
        #at the end of each run, compare it to another variable, maxArea, that tracks the maxValue
        #return maxArea

        ROWS, COLS = len(grid), len(grid[0])
        maxArea = 0
        area = 0
        def dfs(r, c):
            nonlocal area
            grid[r][c] = 0
            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nr, nc = r+dr, c+dc
                if 0 <= nr < ROWS and 0 <= nc < COLS:
                    if grid[nr][nc] == 1:
                        area += 1
                        dfs(nr, nc)
        
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 1:
                    area = 1
                    dfs(i, j)
                    maxArea = max(area, maxArea)
        
        return maxArea