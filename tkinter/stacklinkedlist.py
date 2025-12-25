#stack using linkedlist
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


#so 2 classes(one is for node and stack)
class Stack:
    def __init__(self):
        self.top = None

    def is_empty(self):
        return self.top is None

    def push(self, item):
        new_node = Node(item)
        new_node.next = self.top   
        self.top = new_node        

    def pop(self):
        if self.is_empty():
            return None
        popped_item = self.top.data
        self.top = self.top.next   
        return popped_item

    def peek(self):
        return None if self.is_empty() else self.top.data

#from here it is same code as we did yesterday(no changes)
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


print(is_balanced("(a+b) * {c/[d-e]}"))   # Balanced
print(is_balanced("(a+b] * {c+d}"))       # Not Balanced




 

    


