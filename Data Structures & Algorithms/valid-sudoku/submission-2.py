class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        ROWS, COLS, SUBS = defaultdict(set), defaultdict(set), defaultdict(set)

        for i in range(9):
            for j in range(9):
                num = board[i][j]
                if num != ".":
                    #ROWS
                    if num in ROWS[i]:
                        return False
                    else:
                        ROWS[i].add(num)
                    #COLS
                    if num in COLS[j]:
                        return False
                    else:
                        COLS[j].add(num)
                    #SUBS
                    sub = (i//3)*3 + (j//3)
                    if num in SUBS[sub]:
                        return False
                    else:
                        SUBS[sub].add(num)
        return True

                    


            