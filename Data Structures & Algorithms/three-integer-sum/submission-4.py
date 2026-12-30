class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # [-1,0,1,2,-1,-4]
        # [-4,-1,-1,0,1,2]

        # Hashmap; fix two numbers and look for the third

        # Sort nums to skip duplicates of first and 
        # second numbers easily, while keeping triplets
        # in a consistent order
        nums.sort()
        
        # Frequency map
        count = defaultdict(int)
        for num in nums:
            count[num] += 1
        
        # Result list holding all valid triplets
        res = []

        for i in range(len(nums)): # fix the first number
            count[nums[i]] -= 1 # prevent from using this element twice

            # Skip duplicates of the first element to 
            # prevent duplicate triplets
            if i and nums[i] == nums[i-1]: continue

            for j in range(i+1, len(nums)): # fix the second number
                count[nums[j]] -= 1 # prevent from using this element twice

                # Skip duplicates of the second element to 
                # prevent duplicate triplets
                if j-1>i and nums[j] == nums[j-1]: continue

                # Calculate the target (i.e. the third number)
                target = -(nums[i] + nums[j])

                # Append the triplet to res if found target
                if count[target]: res.append([nums[i], nums[j], target])

            # Restore back to the original frequencies
            # before fixing the next "first number"
            for j in range(i+1, len(nums)):
                count[nums[j]] += 1
        
        return res

