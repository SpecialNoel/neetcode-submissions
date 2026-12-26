class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # zxyzxyz
        # l,r = 0,1
        # s[l],s[r] = z,x --> expand, currMax = max(r-l+1, currMax), l,r = 0,2
        # s[l],s[r] = z,y --> expand, currMax = max(r-l+1, currMax), l,r = 0,3
        # s[l],s[r] = z,z --> shrink, currMax = max(r-l, currMax), l,r = 1,3
        # s[l],s[r] = x,z --> expand, l,r = 1,4
        # s[l],s[r] = x,x --> shrink, l,r = 2,4
        # s[l],s[r] = y,x --> expand, l,r = 2,5
        # s[l],s[r] = y,y --> shrink, l,r = 3,5
        # s[l],s[r] = z,y --> expand, l,r = 3,6
        # s[l],s[r] = z,z --> z is the last char --> return len(substring) or len(substring)-1

        if len(s) <= 1: return len(s)

        l, r = 0, 1
        currMax = 0
        while r < len(s):
            # Expand when the current substring contain unique chars only
            if s[r] not in s[l:r]:
                currMax = max(r-l+1, currMax)
                r += 1
            # Shrink otherwise
            else:
                currMax = max(r-l, currMax)
                l += 1 
        return currMax