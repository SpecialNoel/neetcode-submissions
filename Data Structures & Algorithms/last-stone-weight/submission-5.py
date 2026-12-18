import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        pq = [-s for s in stones]
        heapq.heapify(pq)

        while len(pq) > 1:
            stone1 = heapq.heappop(pq)
            stone2 = heapq.heappop(pq)
            result = stone2 - stone1

            if result != 0:
                heapq.heappush(pq, -result)
        return 0 if not pq else -heapq.heappop(pq)
