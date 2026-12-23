class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        count = 0
        prev = None
        mapping = {")": "(", "}": "{", "]": "["}
        for c in s:
            if c == "(" or c == "[" or c == "{":
                stack.append(c)
            elif stack and stack[-1] == mapping.get(c):
                stack.pop()
            else:
                return False
            prev = c
            count += 1
        return len(stack) == 0