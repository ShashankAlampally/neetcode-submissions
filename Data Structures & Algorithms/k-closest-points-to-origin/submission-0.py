class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        dis = []
        final = []
        for i in points:
            temp = (i[0]**2 + i[1]**2)
            heapq.heappush(dis,(temp,i))
        i = 0
        # print(heapq.heappop(dis)[1])
        while(i < k):
            p = heapq.heappop(dis)
            final.append(p[1])
            i = i + 1
        
        return final