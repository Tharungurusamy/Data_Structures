def is_balanced(expression):
    pairs = {')': '(', '}': '{', ']': '['}
    stack = []
    for i in expression:
        if i in "({[":
            stack.append(i)
        elif i in ")}]":
            if not stack or stack[-1] != pairs[i]:
                return False
            stack.pop()
    return len(stack) == 0
expr = input()
if is_balanced(expr):
    print("Balanced")
else:
    print("Not Balanced")