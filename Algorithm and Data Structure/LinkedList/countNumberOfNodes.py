# Write a method that counts the number of nodes in a singly linked list using traversal.

class ListNode:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None


    def count_nodes(self):
        count =0
        current = self.head
        while current is not None:
            count += 1
            current = current.next
        return count


simpleList = LinkedList()
simpleList.head = ListNode(11)
simpleList.head.next = ListNode(22)
simpleList.head.next.next = ListNode(33)

print("Numbers of Nodes in the List:",simpleList.count_nodes())

