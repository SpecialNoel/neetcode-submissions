class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # Floyd's cycle detection, with a linked list
        # sense: from index i, the next index is nums[i]
        slow, fast = 0, 0

        # Since there are duplicated values in nums, 
        # there must be a cycle in index-next index iteration
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast: break
        
        # First meeting found. Reset slow to 0 and make
        # both slow and fast move one step at a time
        # The index where they meet is the cycle entry,
        # which is the duplicate number
        slow = 0
        while True:
            slow = nums[slow]
            fast = nums[fast]
            if slow == fast: return slow
