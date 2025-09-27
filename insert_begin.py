class Node:
    def __init__(self, val):
        self.data = val
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None
    def insert_begin(self, val):
        newnode = Node(val)
        if self.head is None:
            self.head = newnode
        else:
            newnode.next = self.head
            self.head = newnode
    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("End")
ll = LinkedList()
ll.insert_begin(40)
ll.insert_begin(30)
ll.insert_begin(20)
ll.insert_begin(10)
ll.insert_begin(50)
ll.display()