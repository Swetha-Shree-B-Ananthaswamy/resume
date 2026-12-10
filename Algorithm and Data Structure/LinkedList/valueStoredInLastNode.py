# Write a method that returns the value stored in the last node using traversal.

class ListNode:
    def __init__(self ,data):
        self.data = data 
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None


    def  valueStoredInTheLastNode(self):
        current = self.head
        while current.next is not None:
            current = current.next 
        return current.data

simpleList = LinkedList()
simpleList.head = ListNode(11)
simpleList.head.next = ListNode(12)
simpleList.head.next.next = ListNode(13)
simpleList.head.next.next.next = ListNode(14)
print("The value stored in Last node is: ", simpleList.valueStoredInTheLastNode())