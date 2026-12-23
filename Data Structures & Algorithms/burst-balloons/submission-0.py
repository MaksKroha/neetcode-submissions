class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        cache = {}
    
        def dfs(left, right, bleft, bright):
            if right == left:
                return 0
            elif (left, right) in cache:
                return cache[(left, right)]
            res = 0
            
            for i in range(left, right):
                res = max(
                    res, 
                    dfs(left, i, bleft, nums[i]) 
                    + dfs(i+1, right, nums[i], bright) 
                    + bleft * nums[i] * bright
                )
            cache[(left, right)] = res
            return res
        
        return dfs(0, len(nums), 1, 1)
