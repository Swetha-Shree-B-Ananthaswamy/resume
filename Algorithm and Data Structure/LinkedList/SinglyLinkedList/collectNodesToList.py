# Modify the traversal method to collect all node values into a Python list and return it instead of printing.

class ListNode:
    def __init__(self , data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    
    def collectAllNodesToList(self):
        nodeList = []
        current = self.head
        while current is not None:
            nodeList.append(current.data)
            current= current.next
        return nodeList



simpleList = LinkedList()
simpleList.head = ListNode(11)
simpleList.head.next = ListNode(12)
simpleList.head.next.next = ListNode(13)
simpleList.head.next.next.next = ListNode(14)
print("Nodes in the List :", simpleList.collectAllNodesToList())