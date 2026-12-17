class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        new_triplet = [0, 0, 0]

        for tri in triplets:
            if tri[0] <= target[0] and \
                tri[1] <= target[1] and \
                tri[2] <= target[2]:
                new_triplet[0] = max(new_triplet[0], tri[0])
                new_triplet[1] = max(new_triplet[1], tri[1])
                new_triplet[2] = max(new_triplet[2], tri[2])
        return new_triplet == target