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
    
    def insertAtTheBegining(self , data):
        newNode = ListNode(data)
        newNode.next = self.head
        self.head = newNode 
    

    def inserAtTheEnd(self, data):
        newNode = ListNode(data)

        if self.head is None:
            self.head = newNode
            return
        
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = newNode

    def insertAtThePosition(self, data, position):
        if position < 0:
            raise ValueError("Position must be non- negative")
        
        if position == 0:
            self.insertAtTheBegining(data)
            return
        
        current = self.head
        currentIdx = 0
        while current is not None and currentIdx < position - 1:
            current = current.next
            currentIdx += 1
        
        if current is None:
            raise IndexError("Position is out of range")

        newNode = ListNode(data)
        newNode.next = current.next
        current.next = newNode

# Driver code
sample_list = LinkedList()

print("Initial list")
sample_list.traverse()

print("\nInsert 20 at beginning")
sample_list.insertAtTheBegining(20)
sample_list.traverse()

print("\nInsert 10 at beginning")
sample_list.insertAtTheBegining(10)
sample_list.traverse()

print("\nInsert 30 at end")
sample_list.inserAtTheEnd(30)
sample_list.traverse()

print("\nInsert 25 at position 2")
sample_list.insertAtThePosition(25, 2)
sample_list.traverse()





