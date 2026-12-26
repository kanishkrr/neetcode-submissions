class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        #cycle through every single cell
        #for any cell that contains 1, run DFS on it to eliminate all traces of 1 connected to that one point
        #increment a counter to keep track of islands
        #return the counter (number of islands)

        ROWS, COLS = len(grid), len(grid[0])
        counter = 0

        def dfs(r, c):
            grid[r][c] = "0"
            
            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nr, nc = r+dr, c+dc
                if 0 <= nr < ROWS and 0 <= nc < COLS:
                    if grid[nr][nc] == "1":
                        dfs(nr, nc)

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == "1":
                    counter += 1
                    dfs(i, j)
        
        return counter