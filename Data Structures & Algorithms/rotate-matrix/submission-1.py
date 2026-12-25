class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        # Rotation with four edge cells
        l, r = 0, len(matrix) - 1
        while l < r:
            for i in range(r-l):
                top, bottom = l, r

                # Cache top left
                topLeft = matrix[top][l+i]

                # Move bottom left to top left
                matrix[top][l+i] = matrix[bottom-i][l]

                # Move bottom right to bottom left
                matrix[bottom-i][l] = matrix[bottom][r-i]

                # Move top right to bottom right
                matrix[bottom][r-i] = matrix[top+i][r]

                # Move top left to top right
                matrix[top+i][r] = topLeft
            # Move inwards
            r -= 1
            l += 1