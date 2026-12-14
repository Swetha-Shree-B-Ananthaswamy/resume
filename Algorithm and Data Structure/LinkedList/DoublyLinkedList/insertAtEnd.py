class Node(self, data):
    self.data = data
    self.next = None
    self.prev = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None

    
    def InsertFromEnd(self,data):
        new_node = Node(data)

        if self.head is None:
            self.self = new_node
            return

        current =self.head
        
        while current.next is not none:
            current= current.next
        
        current.next = new_node
        new_node.prev = current

