class MinStack:

    # Example:
    # stack:  (bottom) 3,1,2,5,4 (top)
    # prefix: (bottom) 3 -> 1 -> 1 -> 1 -> 1 (top)
    # stack.pop():  return 4; stack  = 3,1,2,5
    # prefix.pop(): return 1; prefix = 3,1,1,1

    def __init__(self):
        self.stack = []
        # self.minPrefixStack keeps track of the 
        # current minimum that is still in self.stack
        self.minPrefixStack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.minPrefixStack: 
            self.minPrefixStack.append(min(self.minPrefixStack[-1], val))
        else:
            self.minPrefixStack.append(val)

    def pop(self) -> None:
        self.minPrefixStack.pop()
        return self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minPrefixStack[-1]
