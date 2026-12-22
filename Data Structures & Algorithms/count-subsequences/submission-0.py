class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        # we can construct a matrix where each
        # cell would tell how many subsequences
        # starting from i-th index of s of t from 
        # index j
        # i - row index
        # j - column index
        
        # for each j we move forward
        # if s[i] == t[j]
        #   we 
        #   \ c | a | t
        # c | 1  
        # a | |   2
        # a | |   |   3   
        # a | |       
        # t | |       1
        # a | |       1
        #                1
        # caaat       aaat     aaat
        #   &     =>   &    +   &
        # cat         at       cat

        # aaat       
        #  &     =>  &
        # cat
        

        # if s[0] == t[0]
        # that means that the number of sequences
        # equals to the sum of sequences that can 
        # be formed by s[1:] and t[1:] and
        # there might also be another s[0] in s[1:],
        # so the number of sequences that can be formed
        # with s[1:] and t[0:]
        
        # else if s[0] != t[0] 
        # that means that we can still find sequences
        # in s[1:] and t[0:]

        # so the pattern is if elements are equal
        # the cell value equals to the sum of 
        # diagonal and bottom values.
        # If the elements are not equal the cell
        # value equals to the bottom value

        # the resulting matrix has sensible values
        # located only below or on the main diagonal,
        # cause above the diagonal values are useless
        # cause we do not need to know about the number of
        # sequences unless the first part is not known

        # we can use Bottom-Up DP approach

        dp = [[0] * (len(t)+1) for _ in range(len(s) + 1)]
        for i in range(len(dp)):
            dp[i][len(t)] = 1
        
        for i in range(len(dp) - 2, -1, -1):
            for j in range(len(dp[0]) - 2, -1, -1):
                if s[i] == t[j]:
                    dp[i][j] = dp[i+1][j] + dp[i+1][j+1]
                else:
                    dp[i][j] = dp[i+1][j]
        return dp[0][0]