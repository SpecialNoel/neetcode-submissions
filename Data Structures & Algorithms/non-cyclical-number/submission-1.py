class Solution:
    def isHappy(self, n: int) -> bool:
        def getSquareSum(n):
            res = 0
            for c in str(n):
                res += int(c) * int(c)
            return res
        
        memoization = []
        while True:
            tmpN = n
            n = getSquareSum(n)
            if n == 1: return True
            if n in memoization: return False
            memoization.append(n)
        return False