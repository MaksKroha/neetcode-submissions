class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # the solution is the following:
        # for strings 'cat' and 'crabt'

        # we compare the first letter
        # 'c' == 'c'
        # if they are equal, that means that
        # we now have to find the longest common
        # sequence of 'at' and 'rabt'

        # if they weren't equal we would have 
        # 2 possibilities:
        # - find the LCS between 'cat' and 'rabt'
        # - find the LCS between 'at' and 'crabt'

        # for that we can use a 2D matrix 
        #   \ c | a | t
        # c | 
        # r |
        # a |
        # b |
        # t | 

        # mat[i][j] would tell us what is the length
        # of LCS between 'crabt'[i:] and 'cat'[i:]

        # we need to find mat[0][0]
        # for that, we might need mat[1][1] in 
        # case first letters are equal (then, 
        # mat[0][0] = mat[1][1] + 1) or
        # mat[1][0] and mat[0][1] in case they are 
        # not equal (then, mat[0][0] = max(mat[1][0], mat[0][1])

        # that can be done with bottom-up DP approach using
        # brute-forcing (filling all matrix)
        # or using a DFS of BFS

        # DFS approach
        # POV: this solution reaches the time limit
        # def dfs(i, j):
        #     if i == len(text2) or j == len(text1):
        #         return 0
    
        #     if text2[i] == text1[j]:
        #         return dfs(i+1, j+1) + 1
        #     else:
        #         return max(
        #             dfs(i+1, j),
        #             dfs(i, j+1)
        #         )
        # return dfs(0, 0)

        
        # DP Bottom-Up
        mat = [[0] * (len(text1)+1) for _ in range(len(text2)+1)]
        # we need to find the last cell and then
        # iteratively find other cells
        for i in range(len(mat)-2, -1, -1):
            for j in range(len(mat[0])-2, -1, -1):
                if text1[j] == text2[i]:
                    mat[i][j] = 1 + mat[i+1][j+1]
                else:
                    mat[i][j] = max(mat[i+1][j], mat[i][j+1])
        return mat[0][0]