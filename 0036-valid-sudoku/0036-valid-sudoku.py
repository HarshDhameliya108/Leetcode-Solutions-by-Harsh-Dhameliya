class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:

        # solution is that we will create dict of sets for rows and cols and also squares and cheak that if value is dupicates then return false
        # for cheaking squares we will devide row and col by 3 so that it gives round up to 9 squares

        # TC - 9^2, SC - 9^2

        cols = collections.defaultdict(set)
        rows = collections.defaultdict(set)
        squares = collections.defaultdict(set)  # key = (r // 3, c //3)

        for r in range(9):
            for c in range(9):
                if board[r][c] == ".":
                    continue
                if (board[r][c] in cols[c] or 
                    board[r][c] in rows[r] or 
                    board[r][c] in squares[(r//3, c//3 )]):
                    return False
                cols[c].add(board[r][c])
                rows[r].add(board[r][c])
                squares[(r//3, c//3)].add(board[r][c])
        return True

        