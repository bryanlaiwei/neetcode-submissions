class Node:
    def __init__(self, key: int = 0, val: int = 0, prev: Optional['Node'] = None, next: Optional['Node'] = None):
        self.key = key
        self.val = val
        self.prev = prev
        self.next = next

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.d = {} # key: Node
        self.start = Node() # empty dummy
        self.end = Node() # empty dummy
        self.start.next = self.end
        self.end.prev = self.start
    
    def startRemove(self, key: int):
        node = self.d[key]
        self.start.next = node.next
        node.next.prev = self.start
    
    def endInsert(self, key: int):
        node = self.d[key]
        if node.prev and node.next:
            node.prev.next = node.next
            node.next.prev = node.prev

        node.prev = self.end.prev
        node.next = self.end
        self.end.prev.next = node
        self.end.prev = node

    def get(self, key: int) -> int:
        if key in self.d: 
            self.endInsert(key)
            return self.d[key].val
        else: return -1 

    def put(self, key: int, value: int) -> None:
        if key in self.d:
            self.d[key].val = value
            self.endInsert(key)
        else:
            self.d[key] = Node(key = key, val = value)
            self.endInsert(key)

            if len(self.d) > self.capacity:
                key = self.start.next.key
                self.startRemove(key)
                del self.d[key]
        