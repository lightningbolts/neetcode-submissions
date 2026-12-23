class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = [] # contains ints
        for token in tokens:
            # print(stack, "stack")
            if token == "+" or token == "*" or token == "-" or token == "/":
                n1 = stack.pop()
                n2 = stack.pop()

                if token == "+":
                    stack.append(n1 + n2)
                if token == "*":
                    stack.append(n1 * n2)
                if token == "-":
                    stack.append(n2 - n1)
                if token == "/":
                    stack.append(int(n2 / n1))
            else:
                stack.append(int(token))
        
        return stack[0]