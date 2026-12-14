def delete_from_end(head):
    if head is None:
        return None
    
    if head.next == head:
        return None
    
    current = head

    while current.next.next != head:
        current = current.next

    current.next = head
    return head
    
