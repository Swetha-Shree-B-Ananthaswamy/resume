class ListNode:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def traverse(self):
        current = self.head
        while current is not None:
            print(current.data, end=" -> ")
            current = current.next
        print("NULL")

    def deleteFromBegining(self):

        if self.head is None:
            return
        
        self.head = self.head.next

    def deleteByValue(self, target):
        current = self.head
        previous = None

        if current is None:
            return

        if current.data == target:
            self.head = self.head.next
            return
        
        while current is not None and current.data != target:
            previous = current
            current = current.next

        if current is None:
            return
        
        previous.next = current.next

        