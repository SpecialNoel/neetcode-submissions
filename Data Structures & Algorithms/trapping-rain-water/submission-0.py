class Solution:
    def trap(self, height: List[int]) -> int:
        # Example: 
        # [0,2,0,3,1,0,1,3,2,1]
        # find local bank:
        # 1st bank: [2,0,3] -> min(2,3)*1 = 2 water
        # 2nd bank: [3,1,0,1,3] -> min(3,3)*3 - 2 = 7 water

        def getAmountOfWaterAtIndex(leftMax, rightMax, height, i):
            return min(leftMax[i], rightMax[i]) - height[i]
        
        # Two pointers with prefix and suffix lists predefined
        if not height: return 0

        n = len(height)
        leftMax = [0]*n  # prefix maximum list
        rightMax = [0]*n # suffix maximum list

        leftMax[0] = height[0]
        for i in range(1, n):
            leftMax[i] = max(leftMax[i-1], height[i])

        rightMax[n-1] = height[n-1]
        for i in range(n-2, -1, -1):
            rightMax[i] = max(rightMax[i+1], height[i])

        currWater = 0
        for i in range(n):
            currWater += getAmountOfWaterAtIndex(leftMax, rightMax, height, i)
        return currWater

