class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # let's define the array that will show 
        # a subarray with a maximum sum including 
        # element at position i

        # the logic is that at each step
        # we can extend the sum of the left
        # subarray or start from zero
        
        # if left array max sum is negative, then
        # the sum that consists of only element at
        # position i is bigger, and there is no
        # need to extend it, otherwise - if positive
        # then extend

        max_sum = [nums[0]]

        for i in range(1, len(nums)):
            max_sum.append(max(max_sum[i - 1] + nums[i], nums[i]))
        
        return max(max_sum)