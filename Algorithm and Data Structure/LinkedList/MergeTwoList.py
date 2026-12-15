# Definition for a Linked List node
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# Merge two sorted linked lists using a dummy node and pointer comparison
def mergeTwoLists(list1, list2):
    dummy = ListNode(0)
    tail = dummy

    while list1 and list2:

        if list1.val <= list2.val:
            tail.next = list1
            list1 = list1.next
        else
            tail.next = list2
            list2 = list2.next
        
        tail = tail.next
    
    tail.next = list1 if list1 else list2

    return dummy.next

# Driver code
def main():
    # Define 5 test cases different from the raw LeetCode examples
    testCases = [
        ([2, 5, 7], [1, 3, 6, 8]),
        ([1, 1, 1], [1, 1, 1]),
        ([-10, -5, 0, 5], [-7, -3, 2, 10]),
        ([100], [-100]),
        ([0, 10, 20, 30, 40, 50], [5, 15, 25, 35, 45]),
    ]

    for i, (arr1, arr2) in enumerate(testCases, 1):
        # Create linked lists from input arrays
        ll1 = LinkedList()
        ll2 = LinkedList()
        list1 = ll1.create_linked_list(arr1)
        list2 = ll2.create_linked_list(arr2)
        # Merge the two sorted linked lists
        mergedHead = mergeTwoLists(list1, list2)
        # Convert result back to a list for display
        result = toList(mergedHead)
        # Print formatted output
        print(f"{i}.\tlist1: {arr1}")
        print(f"\tlist2: {arr2}")
        print(f"\n\tResult: {result}")
        print("-" * 100)

if __name__ == "__main__":
    main()
