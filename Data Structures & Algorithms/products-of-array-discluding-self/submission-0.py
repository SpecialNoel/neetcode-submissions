class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # nums:   [1,2,3,4] -> [1,2,3,4]
        # prefix: [1,0,0,0] -> [1,1,2,6]
        # suffix: [0,0,0,1] -> [24,12,4,1]
        # res:    [24,12,8,6]

        n = len(nums)
        prefix = [0]*n # handles everything before the index
        suffix = [0]*n # handles everything after the index
        res = [0]*n

        prefix[0] = 1   # nothing to the left of index 0
        suffix[n-1] = 1 # nothing to the right of index n-1

        for i in range(1, n):
            # Calculate the product for the prefix of each index
            prefix[i] = nums[i-1] * prefix[i-1]
        for i in range(n-2, -1, -1):
            # Calculate the product for the suffix of each index
            suffix[i] = nums[i+1] * suffix[i+1]
        for i in range(n):
            res[i] = prefix[i] * suffix[i]
        return res
