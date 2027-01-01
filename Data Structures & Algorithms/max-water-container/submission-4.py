class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # Two Pointer
        # Time:  O(n), for iterating heights
        # Space: O(1), for storing primitive variables
        currMax = 0
        l, r = 0, len(heights)-1

        while l < r:
            # Caclulate rectangle area
            area = (r-l) * min(heights[l], heights[r])

            # Update current seen maximum area
            currMax = max(currMax, area)

            if heights[l] <= heights[r]:
                # Advance left pointer if its corresponding height
                # is shorter. Without doing so, any future area
                # will be limited by this height, meaning that 
                # no larger areas can be produced.
                l += 1
            else:
                # Advance right pointer otherwise
                r -= 1
        return currMax
