class ListNode:
    def __init__(self, data):
        self.data = data
        self.next = None  


class CircularLinkedList:
    def __init__(self):
        self.head = None  


    def traverse(self):
        if self.head is None:
            print("List is Empty ")
            return
        
        current = self.head
        while True:
            print(current.data, end = "->")
            current = current.next

            if current == self.head:
                break
        
        print(current.data ,"(back to head)")



sample_list = CircularLinkedList()

first = ListNode(10)
second = ListNode(20)
third = ListNode(30)

sample_list.head = first
first.next = second
second.next = third
third.next = first   # Make the list circular

# Traverse the circular linked list
print("Traversal of circular linked list:", end=" ")
sample_list.traverse()