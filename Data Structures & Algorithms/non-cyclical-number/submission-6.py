class Solution:
    def isHappy(self, n: int) -> bool:
        def getSquareSum(n):
            res = 0
            while n:
                digit = n%10
                res += digit**2
                n = n // 10
            return res
        
        # Brent's algorithm (root finding)
        slow = n
        fast = getSquareSum(n)
        power = 1 # distance needed before teleporting slow to fast
        lam = 1   # current distance since the last teleportation

        while slow != fast:
            if power == lam:
                slow = fast # teleport slow to fast
                # Increase the distance needed for teleportation
                # to reduce number of comparisons
                power *= 2
                lam = 0 # reset current distance
            fast = getSquareSum(fast) # advance fast
            lam += 1 # increament current distance

        # fast = 1 -> n is a happy nubmber
        # fast = slow and fast != 1 -> cycle exist
        return fast == 1

        