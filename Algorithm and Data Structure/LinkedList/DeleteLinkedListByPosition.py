def deleteAtPosition(self , position):

    if position < 0:
        raise valueError("Position must be non negative")

    if self.head is None:
        return
    
    if position == 0:
        self.head = self.head.next
        return

    current = self.head
    current_idx =0

    while current is not None and current_idx < position - 1:
        current = current.next
        current_idx += 1
    
    if current is None or current.next is None:
        return
    
    current.next = current.next.next
      
