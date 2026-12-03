class Node:

    def __init__(self, keyVal: int, value: int):
        self.key = keyVal
        self.val = value
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        #need left/right dummy pointers
        #need to make insert/remove helper functions
        self.d = {}
        self.c = capacity
        self.left = Node(0, 0)
        self.right = Node(0, 0)

        self.left.next = self.right
        self.right.prev = self.left

    def get(self, key: int) -> int:

        if key in self.d:
            self.remove(self.d[key])
            self.insert(self.d[key])
            return self.d[key].val
        else:
            return -1
        
    def put(self, key: int, value: int) -> None:

        if key in self.d:
            self.d[key].val = value
            self.remove(self.d[key])
            self.insert(self.d[key])
        else:
            n = Node(key, value)
            self.d[key] = n
            self.insert(n)

        if self.c < len(self.d):
            lru = self.left.next
            del self.d[lru.key]
            self.remove(lru)

    def insert(self, node):
        prevNode = self.right.prev
        prevNode.next = node
        node.next = self.right
        self.right.prev = node
        node.prev = prevNode

    def remove(self, node):

        prevNode = node.prev
        nextNode = node.next

        prevNode.next = nextNode
        nextNode.prev = prevNode

    





        
