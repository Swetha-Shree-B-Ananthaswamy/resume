def insert_at_end(self, data):

    new_node = Node(data)

    if self.head is None:
        self.head = new_node
        new_node.next = new_node
        return

    current = self.head
    while current.next != self.head:
        current = current.next

    current.next = new_node
    new_node.next = self.head

