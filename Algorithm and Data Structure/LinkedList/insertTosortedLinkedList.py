# Definition for a Linked List node
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# take pentagon example , you will write the code easily.
# understand the edge condition , quick to write code

def insert(head, insertVal):

    newNode = ListNode(insertVal)

    if head is None:
        newNode.next = newNode
        return
    
    if head == head.next:
        head.next = newNode
        newNode.next = head
        return head
    
    current = head

    while True:

        if current.val <= insertVal and insertVal <= current.next.val:
            break

        if current.val > current.next.val:
            if insertVal >= current.val or insertVal <= current.next.val:
                break
        
        current = current.next

        if current == head:
            break
        
    newNode.next = current.next
    current.next = newNode

    return head

def main():
    # 5 test cases different from the raw LeetCode examples
    testCases = [
        # (list values, insertVal, head_index - index of the node head points to)
        ([1, 3, 5], 4),          # Insert 4 between 3 and 5
        ([1, 3, 5], 6),          # Insert 6 after max (wrap-around point)
        ([1, 3, 5], 0),          # Insert 0 before min (wrap-around point)
        ([2, 2, 2], 2),          # All same values, insert same value
        ([5, 6, 1, 2, 3], -1),   # Insert value smaller than all, head at 5
    ]
    
    for i, (vals, insertVal) in enumerate(testCases, 1):
        # Build circular list
        cll = CircularLinkedList()
        head = cll.create_circular_linked_list(vals)
        
        # Perform insertion
        resultHead = insert(head, insertVal)
        
        # Convert result back to list
        resultList = toList(resultHead)
        
        print(f"{i}.\tList: {vals}")
        print(f"\tinsertVal: {insertVal}")
        print(f"\n\tResult: {resultList}")
        print("-" * 100)

if __name__ == "__main__":
    main()