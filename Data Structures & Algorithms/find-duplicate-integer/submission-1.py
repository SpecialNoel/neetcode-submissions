class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        hashSet = {}
        for num in nums:
            hashSet[num] = hashSet.get(num, 0) + 1
            if hashSet[num] > 1: return num