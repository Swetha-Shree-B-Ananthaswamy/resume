# Write a method that searches for a target value and returns True if found, otherwise False.

class ListNode:
    def __init__(self , data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def searchTarget(self , target):
        current = self.head
        while current is not None:
            if current.data == target:
                return True
            current = current.next
        return False


simpleList = LinkedList()
simpleList.head = ListNode(11)
simpleList.head.next = ListNode(12)
simpleList.head.next.next = ListNode(13)
simpleList.head.next.next.next = ListNode(14)
simpleList.head.next.next.next.next = ListNode(15)

target = 15

print("Search Result:", simpleList.searchTarget(target))
print("Search Result:", simpleList.searchTarget(17))