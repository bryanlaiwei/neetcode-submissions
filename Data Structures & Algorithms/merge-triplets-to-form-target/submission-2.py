class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        x, y, z = 0, 0, 0

        for triplet in triplets:
            if triplet[0] <= target[0] and triplet[1] <= target[1] and triplet[2] <= target[2]:
               x, y, z = max(triplet[0], x), max(triplet[1], y), max(triplet[2], z)

            if x == target[0] and y == target[1] and z == target[2]: return True
        
        return False