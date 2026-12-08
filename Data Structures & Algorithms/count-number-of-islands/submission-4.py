class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        ROWS, COLS = len(grid), len(grid[0])
        count = 0
        iterations = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        def dfs(r, c):
            if grid[r][c] == "1":
                grid[r][c] = "0"

                for dr, dc in iterations:
                    nr, nc = r+dr, c+dc

                    if 0 <= nr < ROWS and 0 <= nc < COLS:
                        dfs(nr, nc)

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == "1":
                    dfs(i, j)
                    count += 1

        return count


        