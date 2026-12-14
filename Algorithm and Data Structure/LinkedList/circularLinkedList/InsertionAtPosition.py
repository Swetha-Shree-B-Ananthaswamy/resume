def insert_after(self, target, data):

    if self.head is None:
        return

    current = self.head
    while True:

        if (current.data == target):
            new_node = Node(data)
            new_node.next = current.next
            current.next = new_node
            return
            

        current= current.next
        if current.next == self.head:
            break

