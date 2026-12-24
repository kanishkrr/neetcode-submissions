class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])
        n = len(word)
        visited = set()

        def backtrack(index, coordinates):
            if index == n:
                return True

            r, c = coordinates
            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nr, nc = r+dr, c+dc
                if 0 <= nr < ROWS and 0 <= nc < COLS and board[nr][nc] == word[index] and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    if backtrack(index+1, (nr, nc)):
                        return True
                    visited.remove((nr, nc))
        
        for i in range(ROWS):
            for j in range(COLS):
                if board[i][j] == word[0]:
                    visited.add((i, j))
                    if backtrack(1, (i, j)):
                        return True
                    visited.remove((i, j))

        return False

            
            