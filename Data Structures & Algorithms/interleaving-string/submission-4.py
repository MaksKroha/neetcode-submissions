class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s1) + len(s2) != len(s3):
            return False


        dp = [[False] * (len(s1)+1) for _ in range(len(s2)+1)]

        for i in range(len(dp) - 1, -1, -1):
            for j in range(len(dp[0]) - 1, -1, -1):
                if i == len(s2) and j == len(s1):
                    dp[i][j] = True
                elif i == len(s2):
                    dp[i][j] = s1[j] == s3[i + j] and dp[i][j+1]
                elif j == len(s1):
                    dp[i][j] = s2[i] == s3[i + j] and dp[i+1][j]
                else:
                    if s1[j] == s2[i] == s3[i + j]:
                        dp[i][j] = dp[i+1][j] or dp[i][j+1]
                    elif s1[j] == s3[i + j]:
                        dp[i][j] = dp[i][j+1]
                    elif s2[i] == s3[i + j]:
                        dp[i][j] = dp[i+1][j]
        return dp[0][0]