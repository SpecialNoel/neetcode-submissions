class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        def binary_search(nums, target):
            left = 0
            right = len(nums) - 1

            while left <= right:
                sum_res = nums[left] + nums[right]
                if sum_res == target:
                    return left, right
                if sum_res > target:
                    right -= 1
                else:
                    left += 1
            return -1, -1
    
        left, right = binary_search(numbers, target)
        return [left+1, right+1]