class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        mat = [[0] * n for _ in range(m)]
        mat[0][0] = 1

        for i in range(1, m * n):
            row = i // n
            col = i % n

            top = 0 if row == 0 else mat[row - 1][col]
            left = 0 if col == 0 else mat[row][col - 1]

            mat[row][col] = top + left
        return mat[-1][-1]