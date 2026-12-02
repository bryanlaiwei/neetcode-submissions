"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head: return None

        iterator, iterator1, = head, head

        while iterator:
            node = Node(x = iterator.val, next = iterator.next)
            iterator.next = node
            iterator = iterator.next.next
        
        while iterator1 and iterator1.next:
            if iterator1.random: iterator1.next.random = iterator1.random.next
            else: iterator1.next.random = None
            iterator1 = iterator1.next.next
        
        curr, cpy = head, head.next
        cpyStart = cpy

        while cpy and cpy.next:
            curr.next = cpy.next
            cpy.next = cpy.next.next
            curr = curr.next
            cpy = cpy.next
        
        curr.next = None
        return cpyStart