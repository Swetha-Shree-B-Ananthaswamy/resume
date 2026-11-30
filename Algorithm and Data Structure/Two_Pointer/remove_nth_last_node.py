#Solution: Remove nth Node from End of List
#Statement
#/ ** 
#
 #Given the head of a singly linked list, remove the 
#nth node from the end of the list and return the head of the modified list.

#Example 1:
#Input: head =[1,2,3,4,5],n=2
#Output:[1,2,3,5]
#Explanation: The 2nd node from the End is 4, so we remove it and the list becomes [1,2,3,5].

#''' */

# One node of a singly linked list
class ListNode:
    # Create a node holding val that points to the next node (None means end of list)
    def __init__(self, val=0, next=None):
        # Store the node's value
        self.val = val
        # Store the link to the next node
        self.next = next


# Builds a linked list from a Python list and returns its head
def to_linked_list(values):
    # Start with no nodes
    head = None
    # Go through the values backwards, so each new node goes in front of the rest
    for val in reversed(values):
        # Create a node pointing to the current head, and make it the new head
        head = ListNode(val, head)
    # Return the first node (None if values was empty)
    return head


# Collects the values of a linked list into a Python list, so it can be printed
def to_list(head):
    # Start with an empty result
    values = []
    # Keep going until we move past the last node
    while head is not None:
        # Save the current node's value
        values.append(head.val)
        # Move to the next node
        head = head.next
    # Return all the collected values
    return values


# Takes the first node of a linked list (head) and which node from the end to remove (n)
# Assumes 1 <= n <= length of the list
def remove_nth_last_node(head, n):

    # Create a placeholder node before head, so removing the head needs no special case
    dummy = ListNode(0, head)
    # slow will stop at the node just BEFORE the one to remove
    slow = dummy
    # fast moves ahead first, to open a gap between the two pointers
    fast = dummy

    # Repeat n + 1 times, so fast ends up n + 1 nodes ahead of slow
    for _ in range(n + 1):
        # Move fast forward one node
        fast = fast.next

    # Move both pointers until fast goes past the last node; the gap stays n + 1
    while fast is not None:
        # Move slow forward one node
        slow = slow.next
        # Move fast forward one node
        fast = fast.next

    # Skip the target node by linking slow to the node after the target
    slow.next = slow.next.next
    # Return the new head (the node after the placeholder)
    return dummy.next


# Example 1: remove the 2nd node from the end; expected [1, 2, 3, 5]
print(to_list(remove_nth_last_node(to_linked_list([1,2,3,4,5]),2)))
# Example 2: remove the 3rd node from the end; expected [1, 2, 3, 4, 6, 7]
print(to_list(remove_nth_last_node(to_linked_list([1,2,3,4,5,6,7]),3)))
