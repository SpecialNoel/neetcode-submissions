class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        # [10,6,9,3,+,-11,*,/,*,17,+,5,+]
        # [10,6,12,-11,*,/,*,17,+,5,+]
        # [10,6,-132,/,*,17,+,5,+]
        # [10,-1,*,17,+,5,+]
        # [-10,17,+,5,+]
        # [7,5,+]
        # [12]

        stack = []
        operators = ['+', '-', '*', '/']
        for token in tokens:
            if token not in operators:
                stack.append(int(token))
            else:
                num1 = stack.pop()
                num2 = stack.pop()
                if token == '+':
                    stack.append(num2+num1)
                elif token == '-':
                    stack.append(num2-num1)
                elif token == '*':
                    stack.append(num2*num1)
                else:
                    stack.append(int(num2/num1))
        return stack[0]
