class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Sliding windows without set
        # Time:  O(n), for iterating chars in s
        # Space: O(m), for storing unique chars in s
        indexMap = {}
        l = 0
        currMax = 0

        for r in range(len(s)):
            # Move the earliest valid starting point to
            # one unit after its previous occurrence, upon
            # encountering the duplicated character
            # This keeps the window (i.e. the substring) valid
            if s[r] in indexMap:
                l = max(indexMap[s[r]] + 1, l)

            # Update the index the character last appeared
            indexMap[s[r]] = r

            # Update the max length, if necessary
            currMax = max(currMax, r-l+1)

        return currMax