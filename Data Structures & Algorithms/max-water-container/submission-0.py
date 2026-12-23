class Solution:
    def maxArea(self, heights: List[int]) -> int:
        def getArea(i, j, h1, h2):
            return (j-i) * min(h1, h2)

        i, j = 0, len(heights)-1
        currMax = 0

        while i < j:
            currArea = getArea(i, j, heights[i], heights[j])
            if currArea > currMax: currMax = currArea
            if heights[i] <= heights[j]:
                i += 1
            else:
                j -= 1
        return currMax
