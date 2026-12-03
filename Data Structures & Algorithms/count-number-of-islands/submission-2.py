class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        #for every unvisited land on grid (x>0) call dfs on it (auto sinks the island), count += 1

        count, ROWS, COLS = 0, len(grid), len(grid[0])

        def dfs(r, c):
            if 0 <= r < ROWS and 0 <= c < COLS:
                if grid[r][c]=="1":
                    grid[r][c]="0"

                    dfs(r-1, c)
                    dfs(r+1, c)
                    dfs(r, c+1)
                    dfs(r, c-1)

        for i in range(ROWS):
            for j in range(COLS):

                if grid[i][j]=="1":
                    dfs(i, j)
                    count+=1

        return count
        

            


        