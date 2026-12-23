class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        nums = [1, *nums, 1]
        cache = {}
    
        def dfs(left, right):
            if right == left:
                return 0
            elif (left, right) in cache:
                return cache[(left, right)]
            res = 0
            
            for i in range(left, right):
                res = max(
                    res, 
                    dfs(left, i) 
                    + dfs(i+1, right) 
                    + nums[left-1] * nums[i] * nums[right]
                )
            cache[(left, right)] = res
            return res
        
        return dfs(1, len(nums)-1)
