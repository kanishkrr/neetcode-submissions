from collections import deque

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        visitedPacific = set()
        visitedAtlantic = set()
        ROWS, COLS = len(heights), len(heights[0])
        q = deque()

        #add up pacific starting points

        for i in range(COLS):
            q.append((0, i))

        for i in range(ROWS):
            q.append((i, 0))

        while q:
            r, c = q.popleft()
            visitedPacific.add((r, c))
            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nr, nc = r+dr, c+dc
                if 0 <= nr < ROWS and 0 <= nc < COLS:
                    if heights[nr][nc] >= heights[r][c] and (nr, nc) not in visitedPacific:
                        q.append((nr, nc))

        for i in range(COLS):
            q.append((ROWS-1, i))
        
        for i in range(ROWS):
            q.append((i, COLS-1))

        while q:
            r, c = q.popleft()
            visitedAtlantic.add((r, c))
            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nr, nc = r+dr, c+dc
                if 0 <= nr < ROWS and 0 <= nc < COLS and (nr, nc) not in visitedAtlantic:
                    if heights[nr][nc] >= heights[r][c]:
                        q.append((nr, nc))

        tempAnswer = visitedPacific & visitedAtlantic
        answer = []

        for tup in tempAnswer:
            r, c = tup
            answer.append([r, c])

        return answer

