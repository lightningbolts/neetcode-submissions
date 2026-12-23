class MinStack:

    def __init__(self):
        self.a = [] # keeps track of elements
        self.b = [] # keep track of min specifically

    def push(self, val: int) -> None:
        # append val to a, append val to stack b
        # if val >= min, then append min to b
        self.a.append(val)

        if len(self.b) == 0:
            self.b.append(val)
        else:
            self.b.append(min(val, self.getMin()))

    def pop(self) -> None:
        # pop val from a and b
        if len(self.a) <= 0 or len(self.b) <= 0:
            return None

        self.a.pop()
        self.b.pop()

    def top(self) -> int:
        # return top of a
        if len(self.a) <= 0:
            return None

        return self.a[-1]

    def getMin(self) -> int:
        # return top of b
        if len(self.b) <= 0:
            return None

        return self.b[-1]
