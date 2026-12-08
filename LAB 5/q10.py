class Stack:

    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            print("Stack is empty")
            return None

        return self.items.pop()

    def peek(self):
        if self.is_empty():
            print("Stack is empty")
            return None

        return self.items[-1]

    def is_empty(self):
        return self.size() == 0

    def size(self):
        count = 0

        for i in self.items:
            count += 1

        return count

# Testing the stack
stack = Stack()

stack.push(10)
stack.push(20)
stack.push(30)

print("Stack:", stack.items)
print("Top item:", stack.peek())
print("Removed:", stack.pop())
print("Stack size:", stack.size())
print("Is empty:", stack.is_empty())