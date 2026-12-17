class Solution:
    def jump(self, nums: List[int]) -> int:
        jumps = 0
        curr_end = 0
        farthest = 0

        for i in range(len(nums)):
            if farthest >= len(nums) - 1:
                return jumps
                
            if i == curr_end:
                curr_end = farthest + 1
                jumps += 1

            farthest = max(farthest, i + nums[i])

