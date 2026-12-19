class Solution:
    def reverseBits(self, n: int) -> int:
        # Bitwise divide and conquer
        # Sort a large chunk at first, then
        # gradually sort smaller chunks until
        # all bits are sorted
        ### Example: 
        # Original:   12345678
        # Swap 4-bit: 56781234
        # Swap 2-bit: 78563412
        # Swap 1-bit: 87654321
        ###

        # Initialize res with n
        res = n
        # Swap the left 16 bits with the right 16 bits
        # 0xFFFFFFFF is basically 32 ones in a row: 0b11111111_11111111_11111111_11111111
        # It is the bit mask which zeroes out 
        # everything above bit 31, keeping only the lowest 32 bits.
        res = (res >> 16) | (res << 16) & 0xFFFFFFFF
        # Swap the 8-bit blocks
        res = ((res & 0xff00ff00) >> 8) | ((res & 0x00ff00ff) << 8)
        # Swap the 4-bit blocks
        res = ((res & 0xf0f0f0f0) >> 4) | ((res & 0x0f0f0f0f) << 4)
        # Swap the 2-bit blocks
        res = ((res & 0xcccccccc) >> 2) | ((res & 0x33333333) << 2)
        # Swap the 1-bit blocks
        res = ((res & 0xaaaaaaaa) >> 1) | ((res & 0x55555555) << 1)
        return res