from functools import reduce


class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        nums = {}

        for num in hand:
            nums[num] = nums.get(num, 0) + 1
        
        for _ in range(len(hand) // groupSize):
            minimum = min(nums)

            for i in range(0, groupSize):
                if minimum + i in nums:
                    if nums[minimum + i] == 1:
                        del nums[minimum + i]
                    else:
                        nums[minimum + i] -= 1
                else:
                    return False
        return True

        