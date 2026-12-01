class Solution:
    def floodFill(
        self, image: list[list[int]], sr: int, sc: int, color: int
    ) -> list[list[int]]:
        old_color = image[sr][sc]

        if old_color == color:
            return image

        rows, cols = len(image), len(image[0])

        def fill(r, c):
            if (r < 0 or r >= rows or c < 0 or c >= cols
                    or image[r][c] != old_color):
                return

            image[r][c] = color

            fill(r - 1, c)
            fill(r + 1, c)
            fill(r, c - 1)
            fill(r, c + 1)

        fill(sr, sc)
        return image