class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        r, c, b = [set() for _ in range(9)], [set() for _ in range(9)], [set() for _ in range(9)]

        for i in range(len(board)):
            for j in range(len(board[i])):

                n = board[i][j]

                if n != ".":

                    if n in r[i]:
                        return False
                    else:
                        r[i].add(n)

                    if n in c[j]:
                        return False
                    else:
                        c[j].add(n)

                    br, bc = i // 3, j // 3
                    bn = br * 3 + bc

                    if n in b[bn]:
                        return False
                    else:
                        b[bn].add(n)

        return True

        