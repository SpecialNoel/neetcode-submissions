class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        res = [[0]*n for _ in range(n)]

        # Rotating 90 degree clockwise means that
        # matrix[i][j] lands in matrix[j][n-1-i]
        for i in range(n):
            for j in range(n):
                res[j][n-1-i] = matrix[i][j]

        # Copy values in res to original matrix
        for i in range(n):
            for j in range(n):
                matrix[i][j] = res[i][j]