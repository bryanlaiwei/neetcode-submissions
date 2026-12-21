class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        x, y, z = 0, 0, 0

        for triplet in triplets:
            triX, triY, triZ = triplet[0], triplet[1], triplet[2]

            if triX<= target[0] and triY <= target[1] and triZ <= target[2]:
               x, y, z = max(triX, x), max(triY, y), max(triZ, z)

            if x == target[0] and y == target[1] and z == target[2]: return True
        
        return False