class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Time:  O(n), for three individual loops
        # Space: O(n), for res, prefix, and suffix

        # o[1,2,4,6]
        # p[1,0,0,0] -> [1,1,2,8]
        # s[0,0,0,1] -> [48,24,6,1]
        # r[48,24,12,8]

        # o[-1,0,1,2,3]
        # p[1,0,0,0,0] -> [1,-1,0,0,0]
        # s[0,0,0,0,1] -> [0,6,6,3,1]
        # r[0,-6,0,0,0]

        prefix = [0]*len(nums)
        suffix = [0]*len(nums)
        res = []

        prefix[0] = 1
        suffix[len(nums)-1] = 1

        # Complete prefix list
        for i in range(1, len(nums)):
            prefix[i] = prefix[i-1] * nums[i-1]

        # Complete suffix list
        for i in range(len(nums)-2, -1, -1):
            suffix[i] = suffix[i+1] * nums[i+1]

        # Add products of prefix and suffix to res
        for i in range(len(nums)):
            res.append(prefix[i] * suffix[i])

        return res