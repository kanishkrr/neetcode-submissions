class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])
        visited = set()

        def backtrack(path, index, coordinates):
            if path == word:
                return True

            row, col = coordinates
            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nr, nc = row+dr, col+dc
                if 0 <= nr < ROWS and 0 <= nc < COLS and (nr, nc) not in visited:
                    if board[nr][nc] == word[index]:
                        visited.add((nr, nc))
                        if backtrack(path + board[nr][nc], index+1, (nr, nc)):
                            return True
                        visited.remove((nr, nc))
        
        for i in range(ROWS):
            for j in range(COLS):
                if board[i][j] == word[0]:
                    visited.add((i, j))
                    if backtrack(word[0], 1, (i, j)):
                        return True
                    visited.remove((i, j))

        return False

        

        