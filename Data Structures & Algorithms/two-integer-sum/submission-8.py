class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mapping = {}

        # nums:          [1,3,4,2]
        # target:        6
        # target - nums: [5,3,2,4]
        # mapping:       {5:0, 3:1, 2:2, 4:3}

        for i in range(len(nums)):
            mapping[target - nums[i]] = i
        
        for i in range(len(nums)):
            if nums[i] in mapping and i != mapping[nums[i]]: return [i, mapping[nums[i]]]

        return None