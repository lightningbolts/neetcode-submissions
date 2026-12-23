class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = ["+", "-", "*", "/"]
        stack = []
        for token in tokens:
            print(stack)
            if token not in operators:
                stack.append(token)
            else:
                n1 = int(stack.pop())
                n2 = int(stack.pop())
                if token == "+":
                    stack.append(str(n2 + n1))
                elif token == "-":
                    stack.append(str(n2 - n1))
                elif token == "*":
                    stack.append(str(n2 * n1))
                else:
                    stack.append(int(n2 / n1))
        return int(stack[0])