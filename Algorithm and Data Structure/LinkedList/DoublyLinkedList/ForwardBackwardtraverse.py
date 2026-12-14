class ListNode:
    def __init__(self,data):
        self.data = data
        self.next = None
        self.prev = None

class DoublyLinkedList:
    
    def __init__(self):
        self.head  = None

    def traverseForward(self):
        current = self.head

        while current is not None:
            print(current.data ,end = " ->")
            current = current.next

        print("NULL")     
    
    def traverseBackward(self):
        current = self.head

        if current is None:
            return

        while current.next is not None:
            current = current.next

        while current is not None:
            print(current.data , end=" ->")
            current = current.prev

        print("NULL")


sample_list = DoublyLinkedList()

first = ListNode(10)
second = ListNode(20)
third = ListNode(30)

sample_list.head = first
first.next = second
second.prev = first
second.next = third
third.prev = second

# Show the difference between forward and backward traversal
print("Forward traversal:", end=" ")
sample_list.traverseForward()

print("\nBackward traversal:", end=" ")
sample_list.traverseBackward()