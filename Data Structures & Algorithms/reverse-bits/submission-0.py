class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        for i in range(32):
            # From least to most significant (right to left),
            # extract one bit at a time
            currBit = (n >> i) & 1
            # Append the bit to the reversed position at res
            res += (currBit << (31-i))
        return res