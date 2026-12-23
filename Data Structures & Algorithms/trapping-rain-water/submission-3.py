class Solution:
    def trap(self, height: List[int]) -> int:
        # Two pointers, without predefined lists
        l, r = 0, len(height)-1
        leftMax, rightMax = height[l], height[r]

        totalWater = 0
        while l < r:
            if leftMax <= rightMax:
                # Left wall is shorter
                l += 1
                # Keep track of current left side maximum
                leftMax = max(leftMax, height[l])
                # If leftMax is greater than height[l],
                # we know that we are in a local bank
                # Add the water stored in current index to the total
                totalWater += leftMax - height[l]
            else: 
                # Right wall is shorter
                r -= 1
                # Keep track of current right side maximum
                rightMax = max(rightMax, height[r])                
                # If rightMax is greater than height[l],
                # we know that we are in a local bank
                # Add the water stored in current index to the total
                totalWater += rightMax - height[r]
        return totalWater