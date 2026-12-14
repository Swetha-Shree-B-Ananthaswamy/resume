def delete_at_position(self, position):
    if position <0:
        return
    
    current = self.head
    index =0

    while current is not None and index < position:
        current = current.next
        index += 1

    if current is None:
        return
    
    if current.prev is  None:
        self.head = self.head.next
        if self.head.prev is not None:
            self.head.prev = None
        return

    if current.next is not None:
        current.next.prev = current.prev

    current.prev.next = current.next
