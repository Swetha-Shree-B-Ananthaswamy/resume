# Delete From the Begining 

class Node:
    def __init(self , data):
        self.data = data
        self. next = None
        self.prev = None


    def InserFromBegining(self,data):
        new_node = Node(data)

        if self.head is not None:
            new_node.next = self.head
            self.head.prev = new_node
        
        self.head = new_node

