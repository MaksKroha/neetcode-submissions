class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        longest_paths = [[0] * len(matrix[0]) for _ in range(len(matrix))]
        modifications = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        def dfs(i, j):
            if longest_paths[i][j] != 0:
                return longest_paths[i][j]
            
            for mod_i, mod_j in modifications:
                if min(i + mod_i, j + mod_j) < 0 or \
                    i + mod_i == len(matrix) or \
                    j + mod_j == len(matrix[0]) or \
                    matrix[i + mod_i][j + mod_j] <= matrix[i][j]:
                    continue

                longest_paths[i][j] = max(
                    longest_paths[i][j],
                    dfs(i + mod_i, j + mod_j) + 1
                )
            longest_paths[i][j] = max(longest_paths[i][j], 1)
            return longest_paths[i][j]
        
        result = 0
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                result = max(result, dfs(i, j))
        return result


