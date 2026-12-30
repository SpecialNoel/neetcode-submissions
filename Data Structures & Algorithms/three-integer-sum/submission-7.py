class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # [-1,0,1,2,-1,-4]
        # [-4,-1,-1,0,1,2]
        
        # Two pointers: fix one number and use two pointers
        # to find the other two numbers
        # For each fixed number, l starts just after i, and
        # r start at the end.
        # Move r to left if current sum is too large
        # Move l to right if current sum is too small
        # Record triplet and skip duplicates if sum is 0

        # Sort nums to skip duplications easily as well
        # as enabling the left-right pointer logic
        nums.sort()
        res = []

        for i, a in enumerate(nums):
            # The rest nums are all positive, no point in
            # iterating them as they won't sum to 0
            if a > 0: break

            # Skip the duplicates for the first number
            if i and a == nums[i-1]: continue

            # Set up pointers
            l, r = i+1, len(nums)-1

            while l < r:
                # Calculate sum
                currSum = a + nums[l] + nums[r]
                # Current sum is too large
                if currSum > 0: r -= 1
                # Current sum is too small
                elif currSum < 0: l += 1
                else: 
                    # Found valid triplet
                    res.append([a, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    # Skip duplicates at the left pointer
                    while nums[l] == nums[l-1] and l < r: l += 1
        return res

        