class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class Stack:
    def __init__(self):
        self.top = None
    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
    def pop(self):
        if self.top is None:
            return None
        popped = self.top.data
        self.top = self.top.next
        return popped
    def peek(self):
        if self.top is None:
            return None
        return self.top.data
    def is_empty(self):
        return self.top is None
def is_balanced(expression):
    pairs = {')': '(', '}': '{', ']': '['}
    stack = Stack()
    for i in expression:
        if i in "({[":
            stack.push(i)
        elif i in ")}]":
            if stack.is_empty() or stack.peek() != pairs[i]:
                return False
            stack.pop()
    return stack.is_empty()
expr = input()
if is_balanced(expr):
    print("Balanced")
else:
    print("Not Balanced")