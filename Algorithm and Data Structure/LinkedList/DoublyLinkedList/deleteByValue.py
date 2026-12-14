def delete_by_value(self, target):

    current = self.head
    while current is not None:

        if current.data == target:

            if current.prev is None:
                self.head = current.next
                if self.head is not None:
                    self.head.prev = None
                return    

            if current.next is not None:
                current.next.prev =  current.prev
            
            current.prev.next = current.next
            return
        current = current.next