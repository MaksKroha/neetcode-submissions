class Solution:
    def longestPalindrome(self, s: str) -> str:
        matrix = [[False] * len(s) for _ in range(len(s))]
        
        res_i1, res_i2 = 0, 0

        for i1 in range(len(matrix) - 1, -1, -1):
            for i2 in range(i1, len(matrix)):
                if i2 - i1 == 0:
                    matrix[i1][i2] = True
                elif i2 - i1 == 1:
                    matrix[i1][i2] = s[i1] == s[i2]
                else:
                    matrix[i1][i2] = s[i1] == s[i2] and matrix[i1+1][i2-1]
                
                if matrix[i1][i2] and res_i2 - res_i1 < i2 - i1:
                    res_i1, res_i2 = i1, i2
        return s[res_i1: res_i2 + 1]
                    