class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # Staircase
        # Starting from the last index of the first row
        # Move down if target is larger than current element
        # Move left if target is smaller than current element
        # Return True if found target; return false if outbound

        numRows, numCols = len(matrix), len(matrix[0])
        row, col = 0, numCols-1

        while row < numRows and col >= 0:
            if matrix[row][col] == target: return True
            elif matrix[row][col] > target: col -= 1
            else: row += 1
        return False