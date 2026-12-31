class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Time:  O(n), for iterating nums to fix the first number
        # Space: O(n), for frequency map

        # Frequency map
        count = defaultdict(int)

        # For each number, fix it as the first number,
        # and try finding the second number in frequency
        # map such that their sum is target
        for i, num in enumerate(nums):
            # Found target
            if target - num in count:
                # i will be the larget index since 
                # if target-num exist in frequency map,
                # it was already handled before, meaning
                # that its index is smaller
                return [count[target - num], i]
            
            # Store first number with its index to frequency map
            count[num] = i