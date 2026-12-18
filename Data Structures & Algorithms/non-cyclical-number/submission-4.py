class Solution:
    def isHappy(self, n: int) -> bool:
        def getSquareSum(n):
            res = 0
            while n:
                digit = n%10
                res += digit**2
                n = n // 10
            return res
        
        # Floyd's cycle detection (tortoise and hare)
        slow = n
        fast = getSquareSum(n)
        while slow != fast:
            slow = getSquareSum(slow)
            fast = getSquareSum(getSquareSum(fast))
        # fast = 1 -> n is a happy nubmber
        # fast = slow and fast != 1 -> cycle exist
        return True if fast == 1 else False

        