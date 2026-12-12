class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        summa = sum(nums)

        if summa % 2 == 1:
            return False
        summa //= 2

        reachable = [False] * (summa + 1)
        reachable[0] = True
        
        for num in nums:
            for i in range(summa, num - 1, -1):
                if reachable[i - num]:
                    reachable[i] = True

        return reachable[-1]


