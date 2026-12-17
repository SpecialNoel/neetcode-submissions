class Solution:
    def findMin(self, nums: List[int]) -> int:
        def binary_search(nums):
            l, r = 0, len(nums) - 1
            minVal = nums[0] # the minimum among visited values

            while l <= r:
                if nums[l] < nums[r]: 
                    # nums[l:r] is in ascending order
                    # global minimum will be the minimum between minVal 
                    # and the minimum value of nums[l:r]
                    return min(minVal, nums[l])
                mid = (l+r)//2
                minVal = min(minVal, nums[mid])
                if nums[mid] >= nums[l]:
                    l = mid+1 # global minimum is on right side
                else:
                    r = mid-1 # global minimum is on left side
            return minVal
        return binary_search(nums)