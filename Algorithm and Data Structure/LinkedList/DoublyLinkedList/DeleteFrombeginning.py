def deleteFromBegining(self ):
    current = self.head
    if current is None:
        return
    self.head = self.head.next
    
    if self.head is not None:
        self.head.prev = None


