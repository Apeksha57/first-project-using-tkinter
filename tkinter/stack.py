class Stack:
    def __init__(self, capacity=100):  
        self.stack = []
        self.capacity = capacity

    def is_empty(self):
        return len(self.stack) == 0

    def is_full(self):
        return len(self.stack) == self.capacity

    def push(self, item):
        if not self.is_full():
            self.stack.append(item)

    def pop(self):
        return None if self.is_empty() else self.stack.pop()

    def peek(self):
        return None if self.is_empty() else self.stack[-1]


def is_balanced(expression):
    stack = Stack()
    pairs = {')': '(', '}': '{', ']': '['}

    for ch in expression:
        if ch in "({[":
            stack.push(ch)
        elif ch in ")}]":
            if stack.is_empty() or stack.peek() != pairs[ch]:
                return "Not Balanced"
            stack.pop()

    return "Balanced" if stack.is_empty() else "Not Balanced"


# Examples
print(is_balanced("(a+b) * {c/[d-e]}"))   # Balanced
print(is_balanced("(a+b] * {c+d}"))       # Not Balanced
