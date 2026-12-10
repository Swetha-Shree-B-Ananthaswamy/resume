class LinkedNode:
    def __init__(self,data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None


    def traverse(self):
        current = self.head

        while current is not None:
            print(current.data)
            current = current.next
        
        print("None")


sample_list = LinkedList()

# Create three nodes manuasample_listy and link them: 10 -> 20 -> 30 -> NUsample_list
sample_list.head = LinkedNode(10)
sample_list.head.next =LinkedNode(20)
sample_list.head.next.next = LinkedNode(30)

# Traverse and print the list
sample_list.traverse()