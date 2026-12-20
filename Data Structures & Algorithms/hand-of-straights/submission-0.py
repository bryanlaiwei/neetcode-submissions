class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0: return False
        hand.sort()
        d = Counter(hand)
        
        for card in hand:
            if d[card] == 0: continue
            for num in range(card, card + groupSize):
                if num in d and d[num] >= 1: d[num] -= 1
                else: return False
        
        return True