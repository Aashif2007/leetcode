class Solution:
    def findPeakGrid(self, mat: list[list[int]]) -> list[int]:
        rows, cols = len(mat), len(mat[0])

        for r in range(rows):
            for c in range(cols):
                value = mat[r][c]

                if (r == 0 or value > mat[r - 1][c]) and \
                   (r == rows - 1 or value > mat[r + 1][c]) and \
                   (c == 0 or value > mat[r][c - 1]) and \
                   (c == cols - 1 or value > mat[r][c + 1]):
                    return [r, c]