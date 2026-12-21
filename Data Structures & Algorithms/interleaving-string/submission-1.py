class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if len(s3) == 0:
            return True
            
        cache = {}

        def dfs(i, point_1, point_2):
            if i == len(s3):
                return False
            elif point_1 == len(s1):
                cache[(i, point_1, point_2)] = s2[point_2:] == s3[i:]
            elif point_2 == len(s2):
                cache[(i, point_1, point_2)] = s1[point_1:] == s3[i:]

            if (i, point_1, point_2) in cache:
                return cache[(i, point_1, point_2)]
            
            left = dfs(i+1, point_1+1, point_2) if s1[point_1] == s3[i] else False
            right = dfs(i+1, point_1, point_2+1) if s2[point_2] == s3[i] else False

            cache[(i, point_1, point_2)] = left or right
            return left or right
        
        return dfs(0, 0, 0)
