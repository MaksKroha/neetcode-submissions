class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        arr = [1] * len(nums)

        for i in range(len(nums)):
            for i2 in range(i):
                if nums[i] > nums[i2]:
                    arr[i] = max(arr[i], arr[i2] + 1)
        return max(arr)