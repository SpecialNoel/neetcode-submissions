class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Sliding window with set
        # Time:  O(n), for iterating chars in s
        # Space: O(m), for storing unique chars in s
        charSet = set()
        l = 0
        currMax = 0

        for r in range(len(s)):
            # Shrink when current substring has duplication,
            # starting from the left
            while s[r] in charSet:
                charSet.remove(s[l])
                l += 1
            # Expand to the right
            charSet.add(s[r])
            currMax = max(currMax, len(charSet))
        return currMax