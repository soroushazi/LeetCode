class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, data):
        self.stack.append(data)
        if self.min_stack:
            self.min_stack.append(min(self.min_stack[-1], data))
        else:
            self.min_stack.append(data)

    def top(self):
        if self.stack:
            return self.stack[-1]
        else:
            pass
    
    def pop(self):
        if self.stack:
            self.stack.pop()
            self.min_stack.pop()
        else:
            pass            

    def getMin(self):
        if self.stack:
            return self.min_stack[-1]
        else:
            pass


minStack = MinStack()
minStack.push(-2)
minStack.push(0)
minStack.push(-3)
print(minStack.getMin())
minStack.pop()
print(minStack.top())
print(minStack.getMin())


