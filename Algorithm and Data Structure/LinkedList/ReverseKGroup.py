# Definition for a Linked List node
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

def reverseKGroup(head, k):

    count =0
    current = head

    while current and count < k:
        current = current.next
        count += 1
    
    if count < k:
        return head

    prev = None
    current = head
    for _ in range(k):
        newNode = current.next
        current.next = prev
        prev = current
        current = newNode
    
    reverseKGroup(current ,k)
    return prev

def main():
    testCases = [
        ([1, 2, 3, 4, 5, 6], 3),        # Two full groups of 3
        ([1, 2, 3, 4, 5, 6, 7, 8], 4),   # Two full groups of 4
        ([10, 20, 30, 40, 50], 1),        # k=1, no change
        ([5, 10, 15, 20, 25, 30, 35], 2), # Three full groups of 2, one leftover
        ([100, 200, 300, 400], 4),        # One full group equal to list length
    ]
    for i, (arr, k) in enumerate(testCases, 1):
        
        ll = LinkedList()
        # Build linked list from array
        head = ll.create_linked_list(arr)
        # Run the algorithm
        resultHead = reverseKGroup(head, k)
        # Convert result back to list
        resultArr = toList(resultHead)
        # Print formatted output
        print(f"{i}.\thead: {arr}")
        print(f"\tk: {k}")
        print(f"\n\tResult: {resultArr}")
        print("-" * 100)

if __name__ == "__main__":
    main()