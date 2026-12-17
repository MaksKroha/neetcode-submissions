class Solution:
    def jump(self, nums: List[int]) -> int:
        big = 10**8
        res = 10**8

        def dfs(i, jumps_count):
            if i == len(nums) - 1:
                return jumps_count
            elif i >= len(nums) or nums[i] == 0:
                return big
            
            shortest_path = big
            for jump in range(nums[i], 0, -1):
                shortest_path = min(shortest_path, dfs(i + jump, jumps_count + 1))

            nums[i] = 0
            return shortest_path
        return dfs(0, 0)