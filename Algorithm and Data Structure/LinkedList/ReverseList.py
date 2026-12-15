# Definition for a Linked List node
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
#from ds_v1.LinkedList.LinkedList import ListNode

def reverseList(head):

    prev = None
    current = head

    while current is not None:
        nextNode = current.next
        current.next = prev
        prev = current
        current = nextNode
    
    return prev



# Driver code
def main():
    # Define 5 test cases (different from LeetCode examples)
    testCases = [
        [3, 7, 1, 9, 4, 6],
        [10],
        [-5000, 0, 5000],
        [100, 200, 300, 400],
        [-1, -2, -3, -4, -5, -6, -7],
    ]

    for i, arr in enumerate(testCases, 1):
        # Build linked list from input array
        ll = LinkedList()
        head = ll.create_linked_list(arr)
        # Reverse the linked list
        reversedHead = reverseList(head)
        # Convert result back to list for display
        result = toList(reversedHead)
        # Print formatted output
        print(f"{i}.\tInput array: {arr}")
        print(f"\tResult: {result}")
        print("-" * 100)

if __name__ == "__main__":
    main()