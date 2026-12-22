class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        # we can create a matrix, where each cell
        # represents the minimum number of transformations
        # in order to form word2[j:] from word1[i:], where 
        # i - number of row
        # j - number of column

        # if letters are equal
        #   we can insert and delete
        # if letters are not equal 
        #   we can insert, delete and replace

        dp = [[10**3] * (len(word2) + 1) for _ in range(len(word1) + 1)]

        for i in range(len(dp)):
            dp[i][-1] = len(dp) - i - 1
        for j in range(len(dp[0])):
            dp[-1][j] = len(dp[0]) - j - 1
        
        for i in range(len(dp) - 2, -1, -1):
            for j in range(len(dp[0]) - 2, -1, -1):
                if word1[i] != word2[j]:
                    dp[i][j] = dp[i+1][j+1] + 1 # replace
                else:
                    dp[i][j] = dp[i+1][j+1] # skip
                
                dp[i][j] = min(
                    dp[i][j],
                    dp[i+1][j] + 1, # delete
                    dp[i][j+1] + 1 # insert
                )
        return dp[0][0]
         