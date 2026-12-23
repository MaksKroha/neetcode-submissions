class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        # each cell shows whether 
        # p[i:] match s[j:], where
        # i - number of row
        # j - number of column
        dp = [[False] * (len(s)+1) for _ in range(len(p)+1)]

        for i in range(len(p)):
            len_new_p = len(p) - i
            if len_new_p % 2 == 1 or p[i:].count("*") * 2 != len_new_p:
                dp[i][-1] = False
            else:
                dp[i][-1] = True
        dp[-1][-1] = True

        s = s + ' '
        p = p + ' '
        for i in range(len(dp)-2, -1, -1):
            if p[i] == "*":
                    continue
            
            for j in range(len(dp[0])-2, -1, -1):
                if p[i+1] == "*":
                    if s[j] == p[i] or p[i] == ".":
                        dp[i][j] = dp[i+2][j+1] or dp[i][j+1] or dp[i+2][j]
                    else:
                        dp[i][j] = dp[i+2][j]
                else:
                    if s[j] == p[i] or p[i] == ".":
                        dp[i][j] = dp[i+1][j+1]
                        
        return dp[0][0]
