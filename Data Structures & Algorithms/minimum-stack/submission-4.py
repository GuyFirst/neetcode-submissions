class MinStack:

    def __init__(self):
        # initiate 2 lists - one to store each val and one that stores current min
        self.val_stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        # pushing to 1 lists of nums, and pushing into the second list something like this "push(min(val,2list.top))"
        self.val_stack.append(val)
        if not self.min_stack:
            self.min_stack.append(val)
        else:
            self.min_stack.append(min(self.min_stack[-1],val))

    def pop(self) -> None:
        #popping from both lists
        self.val_stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        return self.val_stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]
