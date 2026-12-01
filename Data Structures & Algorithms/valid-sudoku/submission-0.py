class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # create sets

        rows = {}
        column = {}
        box = {}

        for i in range(9):
            rows[i] = set()
            column[i] = set()

        for i in range(3):
            for j in range(3):
                box[(i,j)] = set()

        for r in range(9):
            for c in range(9):

                if board[r][c] == ".":
                    continue

                if board[r][c] in rows[r]:
                    return False
                else:
                    rows[r].add(board[r][c])
                
                if board[r][c] in column[c]:
                    return False
                else:
                    column[c].add(board[r][c])
                
                if board[r][c] in box[(r//3,c//3)]:
                    return False
                else:
                    box[(r//3,c//3)].add(board[r][c])

        return True