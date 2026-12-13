class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.heap = nums
        heapq.heapify(self.heap)

        n = len(self.heap)

        while(n > k):
            heapq.heappop(self.heap)
            n -= 1
        self.k = k

        


    def add(self, val: int) -> int:

        if(self.heap == [] or len(self.heap) < self.k):
            heapq.heappush(self.heap,val)
        else:
            current = self.heap[0]
            if(current > val):
                return current
            heapq.heappop(self.heap)
            heapq.heappush(self.heap,val)
        return self.heap[0]
        
