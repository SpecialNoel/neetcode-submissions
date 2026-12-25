class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        # Reverse the matrix vertically
        # 1st row becomes last row, 2nd row becomes
        # the 2nd last row, and so on
        matrix.reverse()

        # Transpose the reversed matrix
        # Switch the top triangular part with 
        # the bottom triangular part
        for i in range(len(matrix)):
            for j in range(i+1, len(matrix[0])):
                tmp = matrix[i][j]
                matrix[i][j] = matrix[j][i]
                matrix[j][i] = tmp