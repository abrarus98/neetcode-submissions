class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        operators = {"+", "-", "*", "/"}
        stack = []
        for i in range(len(tokens)):
            if tokens[i] in operators: # if token is an operator
                right = stack.pop() # last in stack
                left = stack.pop() # second last in stack
                if tokens[i] == "+":
                    stack.append(left + right)
                elif tokens[i] == "-":
                    stack.append(left - right)
                elif tokens[i] == "*":
                    stack.append(left * right)
                else:
                    stack.append(int(left/right))
            else:
                stack.append(int(tokens[i]))

        return stack[-1]

        
        