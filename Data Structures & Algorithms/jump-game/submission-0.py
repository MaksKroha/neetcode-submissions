class Solution:
    def canJump(self, nums: List[int]) -> bool:
        def dfs(i):
            if i == len(nums) - 1:
                return True
            elif i >= len(nums) or nums[i] == 0:
                return False
            
            for jump in range(1, nums[i] + 1):
                if dfs(i + jump):
                    return True

            nums[i] = 0    
            return False
        return dfs(0)
        