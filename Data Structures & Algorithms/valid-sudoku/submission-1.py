class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = {i: [] for i in range(9)}
        cols = {i: [] for i in range(9)}
        squares = {(i, j): [] for i in range(9) for j in range(9)}

        for i in range(len(board)):
            for j in range(len(board[0])):
                # Ignore not numeric values
                if board[i][j] == ".": continue

                # Check existence
                if board[i][j] in rows[i] or board[i][j] in cols[j] or board[i][j] in squares[(i//3, j//3)]: 
                    return False

                # Handle row
                rows[i].append(board[i][j])
                # Handle square
                squares[(i//3, j//3)].append(board[i][j])
                # Handle col
                cols[j].append(board[i][j])

        return True
