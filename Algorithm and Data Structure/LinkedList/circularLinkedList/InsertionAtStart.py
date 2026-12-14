def insert_at_beginning(self, data):

    new_Node = Node(data)

    if self.head is None:
        self.head = new_Node
        new_Node.next = self.head
        return

    new_Node.next = self.head

    current = self.head
    while current.next != self.head:
        current = current.next

    current.next = new_Node
    self.head = new_Node
