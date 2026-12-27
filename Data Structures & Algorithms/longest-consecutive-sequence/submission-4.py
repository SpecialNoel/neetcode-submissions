class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Hashmap
        # Example: say we have [1,2,4,5], and num is 3
        # We "add" num to the list -> [1,2,3,4,5]
        # We set numMap[3] = 2+2+1 = 5.
        # Then, we need to update the recorded length at numMap[0] and numMap[4].
        # The sequence length of left neighbor changes from 2 to 5,
        # and the sequence length of right neighbor changes from 2 to 5.
    
        numMap = defaultdict(int)
        maxLength = 0

        for num in nums:
            if not numMap[num]:
                # The sequence length of num is the sum of sequence
                # lengths of its neighbors, plus one
                numMap[num] = numMap[num-1] + numMap[num+1] + 1

                # Update the recorded sequence length which starts with
                # the first num of the left neighbor
                numMap[num - numMap[num-1]] = numMap[num]

                # Update the recorded sequence length which starts with
                # the last num of the right neightbor
                numMap[num + numMap[num+1]] = numMap[num]

                # Update the maximum sequence length currently seen
                maxLength = max(maxLength, numMap[num])
        return maxLength