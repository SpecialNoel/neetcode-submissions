class Solution:
    def isValid(self, s: str) -> bool:
        pStack = []

        d = {
            ')': '(',
            '}': '{',
            ']': '[',
        }

        for p in s:
            if p in d: # p is close
                if pStack and pStack[-1] == d[p]: # top is open
                    pStack.pop() # pop top to cancel out this pair
                else:
                    # Either p is leftest parenthese or we have two closes in a row
                    # We shouldn't have two closes in a row since pairs will always
                    # be cancelled out in previous steps
                    return False
            else:
                pStack.append(p) # two opens
        return not pStack