class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        for i in range(len(stones)):
            stones[i] = -stones[i]
        heapq.heapify(stones)

        while(len(stones) > 1):
            p = heapq.heappop(stones)
            q = heapq.heappop(stones)
            heapq.heappush(stones,-(q-p))
        
        return -stones[0]