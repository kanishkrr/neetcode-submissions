from collections import deque
class Solution:
    def solve(self, board: List[List[str]]) -> None:

        #same thing with multi-source BFS
        #start at all of the 'O' letters that are at an edge
        #fully traverse them to other 'O' letters, and add all of them to a set called safe
        #after we know which one's are safe, change every remaining letter to 'X'
        
        ROWS, COLS = len(board), len(board[0])
        safe = set()
        q = deque()

        for i in range(COLS):
            if board[0][i] == 'O':
                q.append((0, i))
            
            if board[ROWS-1][i] == 'O':
                q.append((ROWS-1, i)) 

        for i in range(1, ROWS-1):
            if board[i][0] == 'O':
                q.append((i, 0))
            
            if board[i][COLS-1] == 'O':
                q.append((i, COLS-1))

        while q:
            r, c = q.popleft()
            safe.add((r, c))

            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nr, nc = r+dr, c+dc

                if 0 <= nr < ROWS and 0 <= nc < COLS and ((nr, nc) not in safe):
                    if board[nr][nc] == 'O':
                        q.append((nr, nc))

        print(safe)

        for i in range(ROWS):
            for j in range(COLS):
                if (i, j) not in safe:
                    board[i][j] = 'X'

 

        