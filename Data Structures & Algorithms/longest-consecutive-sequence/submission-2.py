class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # [0,3,2,5,4,6,1,1] -> [0,1,2,3,4,5,6] -> 7
        # [2,20,4,10,3,4,5] -> [2,3,4,5] -> 4

        # Hashset
        numSet = set(nums)
        longestLen = 0

        for num in numSet:
            # num is the start of a sequence if num-1 is not in the set,
            # since sequence needs to be consecutive
            if num-1 not in numSet:
                # Find the longest streak with this num as the start of a sequence
                currLen = 1
                while num+currLen in numSet:
                    currLen += 1
                longestLen = max(longestLen, currLen)

        return longestLen