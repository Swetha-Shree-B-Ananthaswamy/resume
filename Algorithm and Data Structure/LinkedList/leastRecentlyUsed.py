class Node:
    def __init__(self ,key,value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUcache:
    def __init__(self , capacity):
        self.cache = {}
        self.cap = capacity
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def removeNode(self ,node):
        #Successfully removed node from the linkedList.
        node.prev.next = node.next
        node.next.prev = node.prev

    def addToFront(self,node):

        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node


    def get(self ,key):
        # If node already there in cache
        if key in self.cache:
            node = self.cache[key]
            self.removeNode(node)
            self.addToFront(node)
            return node.val
        return -1

    def put(self ,key, val):
        if key in self.cache:
            node = self.cache[key]
            value = node.val
            self.removeNode(node) 
            self.addToFront(node)
        
        else:
            #if key not present
            newNode = Node(key,value)
            cache[key] = newNode
            self.addToFront(newNode)

            if len(self.cache) > self.cap:
                lruNode = self.tail.prev
                self.removeNode(lruNode)
                del self.cache[lruNode.key]


def runLRUCache(operations, arguments):
    """Execute a sequence of LRU cache operations and return results."""
    results = []
    cache = None

    for op, args in zip(operations, arguments):
        if op == "LRUCache":
            cache = LRUCache(args[0])
            results.append(None)
        elif op == "get":
            results.append(cache.get(args[0]))
        elif op == "put":
            cache.put(args[0], args[1])
            results.append(None)

    return results


def main():
    testCases = [
        (
            ["LRUCache", "put", "put", "get", "get"],
            [[1], [5, 100], [6, 200], [5], [6]],
        ),
        (
            ["LRUCache", "put", "put", "put", "get", "put", "get", "get", "get"],
            [[3], [10, 10], [20, 20], [30, 30], [10], [40, 40], [20], [30], [40]],
        ),
        (
            ["LRUCache", "put", "put", "get", "put", "get", "get"],
            [[2], [7, 70], [7, 77], [7], [8, 80], [7], [8]],
        ),
        (
            ["LRUCache", "put", "put", "get", "put", "get", "get"],
            [[2], [1, 10], [2, 20], [1], [3, 30], [1], [2]],
        ),
        (
            ["LRUCache", "put", "put", "put", "get", "put", "put", "get", "get", "get", "get"],
            [[3], [100, 1], [200, 2], [300, 3], [200], [400, 4], [500, 5], [100], [200], [400], [500]],
        ),
    ]

    for i, (ops, args) in enumerate(testCases, 1):
        results = runLRUCache(ops, args)
        formatted = [str(r) if r is not None else "null" for r in results]
        print(f"{i}.\tInput operations: {ops}")
        print(f"\tInput arguments: {args}")
        print(f"\tResult: [{', '.join(formatted)}]")
        print("-" * 100)


if __name__ == "__main__":
    main()