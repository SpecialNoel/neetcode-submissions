class Solution:
    def isHappy(self, n: int) -> bool:
        def getSquareSum(n):
            res = 0
            while n:
                digit = n%10
                res += digit**2
                n = n // 10
            return res
        
        memoization = []
        while True:
            tmpN = n
            n = getSquareSum(n)
            if n == 1: return True
            if n in memoization: return False
            memoization.append(n)
        return False