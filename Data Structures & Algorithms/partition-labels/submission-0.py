class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        end_indexes = {}
        for i in range(len(s)):
            end_indexes[s[i]] = i
        
        arr = []
        start, farthest = 0, 0

        for i in range(len(s)):
            farthest = max(farthest, end_indexes[s[i]])

            if i == farthest:
                arr.append(farthest - start + 1)
                start = farthest + 1
        return arr

        