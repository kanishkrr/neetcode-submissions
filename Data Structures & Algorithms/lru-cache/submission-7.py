class Node:
    def __init__(self, key=None, val=None):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.left = Node() #least recent
        self.right = Node() #most recent
        self.left.next = self.right
        self.right.prev = self.left
        self.capacity = capacity
        self.cache = {}
        

    def get(self, key: int) -> int:
        if key in self.cache:
            value = self.cache[key].val
            self.remove(key)
            self.insert(key)
            return value
        return -1
        
    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key].val=value
            self.remove(key)
            self.insert(key)
        else:
            node = Node(key, value)
            self.cache[key] = node
            self.insert(key)

        if len(self.cache)>self.capacity:
            oldKey = self.left.next.key
            self.remove(oldKey)
            del self.cache[oldKey]

        

    def remove(self, key: int) -> None:
        node = self.cache[key]
        prev = node.prev
        next = node.next
        prev.next = next
        next.prev = prev

    def insert(self, key: int) -> None:
        node = self.cache[key]
        prev = self.right.prev
        prev.next = node
        node.prev = prev
        node.next = self.right
        self.right.prev = node



