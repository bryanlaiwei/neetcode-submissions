class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0: return False
        hand.sort()
        d = Counter(hand)

        for face in hand:
            if d[face] == 0: continue
            for val in range(face, face + groupSize):
                if val in d and d[val] >= 1: d[val] -= 1
                else: return False
        
        return True