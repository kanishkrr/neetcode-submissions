from collections import deque

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        atlantic, pacific = set(), set()

        q = deque()
        for i in range(COLS):
            q.append((0, i))
            pacific.add((0, i))
        for i in range(1, ROWS):
            q.append((i, 0))
            pacific.add((i, 0))

        while q:
            r, c = q.popleft()

            for dr, dc in [(1, 0), (-1, 0), (0, -1), (0, 1)]:
                nr, nc = r+dr, c+dc
                if 0 <= nr < ROWS and 0 <= nc < COLS and (nr, nc) not in pacific:
                    if heights[nr][nc] >= heights[r][c]:
                        q.append((nr, nc))
                        pacific.add((nr, nc))

        
        for i in range(COLS):
            q.append((ROWS-1, i))
            atlantic.add((ROWS-1, i))
        for i in range(ROWS-1):
            q.append((i, COLS-1))
            atlantic.add((i, COLS-1))
        
        while q:
            r, c = q.popleft()

            for dr, dc in [(1, 0), (-1, 0), (0, -1), (0, 1)]:
                nr, nc = r+dr, c+dc
                if 0 <= nr < ROWS and 0 <= nc < COLS and (nr, nc) not in atlantic:
                    if heights[nr][nc] >= heights[r][c]:
                        q.append((nr, nc))
                        atlantic.add((nr, nc))
                    
        ans = pacific & atlantic
        res = []

        for r, c in ans:
            res.append([r, c])
            
        return res
    

