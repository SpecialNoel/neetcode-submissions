class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Build mapping of num-freq pairs
        count = {}
        for num in nums:
            count[num] = 1 + count.get(num, 0)

        # Build frequency buckets for each index
        freq = [[] for i in range(len(nums) + 1)]
        for num, cnt in count.items():
            # Group number with the same count into one bucket
            freq[cnt].append(num)
        
        # Retrieve k most-frequent nums from freq buckets
        res = []
        for i in range(len(freq)-1, 0, -1):
            for num in freq[i]:
                res.append(num)
                if len(res) == k: return res
        return None