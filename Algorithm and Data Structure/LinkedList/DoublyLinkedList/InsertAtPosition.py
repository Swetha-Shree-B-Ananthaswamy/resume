class Node:
    def __init(self , data):
        self.data = data
        self. next = None
        self.prev = None

    def insert_after_value(self , target , data):
        current  = self.head
        while current is not None and current.data != target :
            current = current.next
    
        if current is None:
            return
    
        new_node = Node(data)
        new_node.next = current.next
        new_node.prev = current

        if current.next is not None:
            current.next.prev = new_node
    
         current.next = new_node

