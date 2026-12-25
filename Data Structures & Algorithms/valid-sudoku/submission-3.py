class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set) # {i: [] for i in range(9)}
        cols = defaultdict(set) # {i: [] for i in range(9)}
        squares = defaultdict(set) # {(i, j): [] for i in range(9) for j in range(9)}

        for i in range(len(board)):
            for j in range(len(board[0])):
                # Ignore not numeric values
                if board[i][j] == ".": continue

                # Check current value's existence in rows, cols, and squares
                if board[i][j] in rows[i] or board[i][j] in cols[j] or board[i][j] in squares[(i//3, j//3)]: 
                    return False

                # Update rows
                rows[i].add(board[i][j])
                # Update squares
                squares[(i//3, j//3)].add(board[i][j])
                # Update cols
                cols[j].add(board[i][j])

        return True
