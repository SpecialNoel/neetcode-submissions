class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = [] # stack[-1] tracks the slowest bottleneck time

        # Form position-speed pairs
        positionSpeedList = []
        for i in range(len(position)):
            positionSpeedList.append((position[i], speed[i]))
        
        # Sort them by position in descending order so that 
        # a car can only be blocked by cars which start ahead of it
        # Sorting in this order allows us to find the final arrival
        # time of each car in a single pass, rather than in multiple passes
        # via sorting in ascending order
        positionSpeedList.sort(key=lambda x: x[0], reverse=True)

        for position, speed in positionSpeedList:
            time = (target - position) / speed
            # Update stack if nothing is on the stack, or
            # the time used by current car indicates that
            # it will never catch up the latest car on current stack
            # meaning that the current car will be on a new fleet
            if not stack or time > stack[-1]:
                stack.append(time)

        return len(stack) # each item in stack represents a different fleet
