class Node:
    def __init__(self, key=0, val=0, prev=None, next=None):
        self.key = key
        self.val = val
        self.prev = prev
        self.next = next

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.d = {} # key: node
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        if key in self.d: 
            node = self.d[key]

            node.prev.next = node.next
            node.next.prev = node.prev

            node.prev = self.tail.prev
            node.next = self.tail

            self.tail.prev.next = node
            self.tail.prev = node
            
            return node.val
            
        else: return -1
        
    def put(self, key: int, value: int) -> None:
        if key in self.d:
            self.d[key].val = value
            node = self.d[key]

            node.prev.next = node.next
            node.next.prev = node.prev

            node.prev = self.tail.prev
            node.next = self.tail
        
        else:
            if len(self.d) >= self.capacity:
                delKey = self.head.next.key
                self.head.next = self.head.next.next
                self.head.next.prev = self.head
                del self.d[delKey]
                
            self.d[key] = Node(key = key, val = value, prev = self.tail.prev, next = self.tail)
            node = self.d[key]

        self.tail.prev.next = node
        self.tail.prev = node
