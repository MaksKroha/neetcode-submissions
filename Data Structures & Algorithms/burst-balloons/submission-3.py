class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        # nums = [1, *nums, 1]
        # cache = {}
    
        # def dfs(left, right):
        #     if right == left:
        #         return 0
        #     elif (left, right) in cache:
        #         return cache[(left, right)]
        #     res = 0
            
        #     for i in range(left, right):
        #         res = max(
        #             res, 
        #             dfs(left, i) 
        #             + dfs(i+1, right) 
        #             + nums[left-1] * nums[i] * nums[right]
        #         )
        #     cache[(left, right)] = res
        #     return res
        
        # return dfs(1, len(nums)-1)
        nums = [1] + nums + [1]
        dp = [[0] * len(nums) for _ in range(len(nums))]

        for i in range(len(nums)-2, 0, -1):
            for j in range(i+1, len(nums)):
                for ii in range(i, j):
                    dp[i][j] = max(
                        dp[i][j],
                        dp[i][ii] 
                        + dp[ii+1][j]
                        + nums[i-1] * nums[ii] * nums[j] 
                    )
        return dp[1][-1]

