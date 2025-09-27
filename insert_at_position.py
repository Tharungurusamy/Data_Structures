class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None

    def insert_begin(self, val):
        new_node = Node(val)
        new_node.next = self.head
        self.head = new_node
    def insert_at_position(self, pos, val):
        new_node = Node(val)
        if pos == 1:
            self.insert_begin(val)
            return
        if pos < 1:
            return
        temp = self.head
        for i in range(1, pos - 1):
            if temp is None:
                return
            temp = temp.next
        if temp is None:
            return
        new_node.next = temp.next
        temp.next = new_node
    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")