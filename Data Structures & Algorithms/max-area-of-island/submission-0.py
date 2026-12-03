class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        ROWS, COLS = len(grid), len(grid[0])

        maxArea=0

        def dfs(r, c):
            
            if not 0 <= r < ROWS or not 0 <= c < COLS:
                return 0

            if grid[r][c] == 0:
                return 0

            grid[r][c]=0

            return dfs(r+1, c) + dfs(r-1, c) + dfs(r, c+1) + dfs(r, c-1)+1 

        for i in range(ROWS):
            for j in range(COLS):

                maxArea = max(maxArea, dfs(i, j))
        
        return maxArea
        
        