class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = -11

        curr_min, curr_max = 1, 1
        for num in nums:
            curr_min, curr_max = min(curr_max * num, num, curr_min * num), max(curr_min * num, num, curr_max * num)
            res = max(res, curr_max)
        return res

