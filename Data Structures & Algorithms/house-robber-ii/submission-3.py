class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) <= 3:
            return max(nums)

        arr1 = [nums[0], nums[1], nums[2] + nums[0]]
        for i in range(3, len(nums) - 1):
            arr1.append(nums[i] + max(arr1[-2], arr1[-3]))

        nums[3] += nums[1]
        for i in range(4, len(nums)):
            nums[i] += max(nums[i-3], nums[i-2])
        
        return max(nums[-1], arr1[-1], arr1[-2], nums[-2])
